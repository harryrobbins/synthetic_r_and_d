"""Charts for the agent: a Vega-Lite spec from the model, data from a dataset a tool returned.

The model never supplies numbers: any `data` in its spec is removed and the dataset's rows are bound instead. Fields
the encoding uses must exist in the dataset (or be made by a transform). Colours are the theme's: the categorical
order validated with the dataviz skill's script (passes CVD checks; contrast WARN, so every chart offers its data as
a table), with "this return" drawn in ink against grey peers when the spec encodes `is_this_return`.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CATEGORICAL = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, PEER = "#0b0c0c", "#b1b4b6"
THEME = {
    "font": "Arial, sans-serif",
    "background": "#ffffff",
    "view": {"stroke": None},
    "title": {"anchor": "start", "fontSize": 15, "fontWeight": 700, "color": INK, "subtitleColor": "#505a5f", "subtitleFontSize": 12},
    "axis": {"labelColor": INK, "titleColor": INK, "labelFontSize": 12, "titleFontSize": 12, "gridColor": "#e8e8e8",
             "domainColor": "#b1b4b6", "tickColor": "#b1b4b6", "titleFontWeight": 400},
    "legend": {"labelColor": INK, "titleColor": INK, "labelFontSize": 12, "titleFontSize": 12, "orient": "bottom"},
    "header": {"labelColor": INK, "titleColor": INK, "labelFontSize": 12},
    "range": {"category": CATEGORICAL},
    "mark": {"color": CATEGORICAL[0]},
    "bar": {"cornerRadiusEnd": 2},
    "line": {"strokeWidth": 2},
    "point": {"size": 60, "filled": True},
    "tick": {"thickness": 2},
}
_VALIDATOR = None


def validator():
    global _VALIDATOR
    if _VALIDATOR is None:
        import jsonschema
        schema = json.loads((HERE / "vega-lite-schema.json").read_text())
        _VALIDATOR = jsonschema.Draft7Validator(schema)
    return _VALIDATOR


def _walk(o, fn):
    if isinstance(o, dict):
        fn(o)
        for v in o.values():
            _walk(v, fn)
    elif isinstance(o, list):
        for v in o:
            _walk(v, fn)


def _fields_used(spec):
    used = set()

    def f(d):
        if isinstance(d.get("field"), str):
            used.add(d["field"].split(".")[0])
    for k in ("encoding", "facet", "layer", "hconcat", "vconcat", "concat", "spec"):
        if k in spec:
            _walk(spec[k], f)
    return used


def _fields_made(spec):
    made = set()

    def f(d):
        for t in d.get("transform", []) if isinstance(d.get("transform"), list) else []:
            for key in ("as",):
                v = t.get(key)
                if isinstance(v, str):
                    made.add(v)
                elif isinstance(v, list):
                    made.update(x for x in v if isinstance(x, str))
            for a in t.get("aggregate", []) or []:
                if isinstance(a, dict) and a.get("as"):
                    made.add(a["as"])
            for a in t.get("window", []) or []:
                if isinstance(a, dict) and a.get("as"):
                    made.add(a["as"])
            if "fold" in t and "as" not in t:
                made.update({"key", "value"})
    _walk(spec, f)
    return made


def _strip_colours(spec):
    """The theme owns colour: drop literal colours and colour schemes the model wrote."""
    def f(d):
        for k in ("color", "fill", "stroke"):
            if isinstance(d.get(k), str) and (d[k].startswith("#") or d[k].isalpha()) and k in d and "field" not in d:
                d.pop(k, None)
        enc = d.get("encoding")
        if isinstance(enc, dict):
            for ch in ("color", "fill", "stroke"):
                c = enc.get(ch)
                if isinstance(c, dict):
                    c.pop("value", None) if isinstance(c.get("value"), str) else None
                    if isinstance(c.get("scale"), dict):
                        c["scale"].pop("range", None)
                        c["scale"].pop("scheme", None)
                    if c.get("field") == "is_this_return":   # this return in ink, peers in grey
                        c["scale"] = {"domain": [False, True], "range": [PEER, INK]}
                        c.setdefault("legend", {"title": None, "labelExpr": "datum.value ? 'This return' : 'Others'"})
        m = d.get("mark")
        if isinstance(m, dict):
            for k in ("color", "fill", "stroke"):
                m.pop(k, None)
    _walk(spec, f)


def _axis_formats(spec, dataset):
    """Readable axes without the model's help: money in £m or £bn, shares as percentages."""
    def f(d):
        enc = d.get("encoding")
        if not isinstance(enc, dict):
            return
        for ch in ("x", "y"):
            e = enc.get(ch)
            if not (isinstance(e, dict) and e.get("type") == "quantitative" and isinstance(e.get("field"), str)) or e.get("aggregate"):
                continue
            axis = e.setdefault("axis", {}) if e.get("axis", {}) is not None else None
            if axis is None or "format" in axis or "labelExpr" in axis:
                continue
            vals = [abs(r[e["field"]]) for r in dataset["rows"] if isinstance(r.get(e["field"]), (int, float)) and not isinstance(r.get(e["field"]), bool)]
            if not vals:
                continue
            top = max(vals)
            if top >= 1e9:
                axis["labelExpr"] = "format(datum.value / 1e9, ',.1~f') + 'bn'"
            elif top >= 1e6:
                axis["labelExpr"] = "format(datum.value / 1e6, ',.0~f') + 'm'"
            elif top >= 1e4:
                axis["labelExpr"] = "format(datum.value / 1e3, ',.0~f') + 'k'"
            elif top <= 1 and (e["field"].startswith("share") or e["field"] in ("value",) and all(v <= 1 for v in vals)):
                axis["format"] = ".0%"
    _walk(spec, f)


def build(dataset, spec, title, caption=""):
    """Return (vega-lite spec bound to the dataset, problems). Raises ValueError if the spec cannot be used."""
    if not isinstance(spec, dict):
        raise ValueError("spec must be a Vega-Lite object")
    spec = copy.deepcopy(spec)
    for k in ("data", "datasets", "$schema", "config", "usermeta"):
        spec.pop(k, None)

    def strip_data(d):
        d.pop("data", None)
    for k in ("layer", "hconcat", "vconcat", "concat"):
        if isinstance(spec.get(k), list):
            for sub in spec[k]:
                if isinstance(sub, dict):
                    _walk(sub, strip_data)
    cols = set(dataset["columns"])
    missing = sorted(_fields_used(spec) - cols - _fields_made(spec))
    if missing:
        raise ValueError(f"fields not in dataset: {missing}; dataset columns are {sorted(cols)}")
    _strip_colours(spec)
    _axis_formats(spec, dataset)
    spec["$schema"] = "https://vega.github.io/schema/vega-lite/v6.json"
    spec["data"] = {"values": dataset["rows"]}
    spec["title"] = {"text": title, **({"subtitle": caption} if caption else {})}
    spec["description"] = f"{title}. {caption} Data: {dataset['name']}."
    spec["config"] = THEME
    if not any(k in spec for k in ("facet", "hconcat", "vconcat", "concat", "repeat")):
        spec.setdefault("width", "container")
    spec.setdefault("autosize", {"type": "fit-x", "contains": "padding"})
    errs = sorted(validator().iter_errors(spec), key=lambda e: len(list(e.path)))
    if errs:
        e = errs[0]
        raise ValueError(f"invalid Vega-Lite at {'/'.join(map(str, e.path)) or 'top level'}: {e.message[:300]}")
    return spec
