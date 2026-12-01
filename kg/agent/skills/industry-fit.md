# Does the R&D relate to the company's trade?

Use for: "does this fit the company's business", "why is the SIC fit poor", "what industry is this work".

1. `technology_profile(claim)`: registered SIC code and its rank for the work (of 731), best-fitting codes, the
   company's own trade description where the pack gives one.
2. `findings(claim, "R38")` if it fired.
3. Explain: relevant R&D must relate to the company's trade, or a trade to be derived from it (CTA 2009 s.1042;
   CTA 2010 s.1042 includes R&D that may lead to or facilitate an extension of the trade). SIC codes are
   self-declared and often out of date, so a poor fit is a question, never a finding on its own.
4. Note that "best fit" reflects the subject of the work, not the company's activity: an ML company working on
   freight data can best fit a freight code.
5. Chart if useful: the technology-area mix (areas_dataset) as a bar.
