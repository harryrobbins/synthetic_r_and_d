#### 5.7.5 WP5: compression for constrained deployment (17 June to 21 August 2024)

The model accepted at the end of WP4 (the teacher) needed about 38 GB at 16-bit precision for its largest inputs.

**H5a: post-training quantisation.** CLS-EXP-50 to CLS-EXP-53 (17 June to 12 July) tested 8-bit and 4-bit post-training quantisation. The 8-bit version lost 0.4 F1 points and came to 14.8 GB, but its 95th-percentile latency was 5.9 s per page, above the 4 s target. The 4-bit version lost 3.9 points, above the 1.5-point limit. Both were rejected.

**H5b: distillation with quantisation-aware training.** The hypothesis was that a student model of about 410 million parameters, trained by distillation from the teacher (Hinton et al., 2015) with quantisation-aware training (Jacob et al., 2018), could meet all three constraints. CLS-EXP-54 to CLS-EXP-58 (15 July to 7 August) showed that distilling the whole pipeline lost 2.2 points, because the calibration of the cross-reference classifier degraded. In CLS-EXP-59 and CLS-EXP-60 (8 to 20 August) the team added a calibration term to the distillation loss and distilled the clause encoder and pooling layers separately. This brought the loss to 1.1 F1 points, with a memory footprint of 9.2 GB and a 95th-percentile latency of 3.4 s per page. The sprint review on 21 August 2024 accepted the result (CLS-SR-2024-08). Uncertainty 4 was resolved.

#### 5.7.6 WP6: integration and validation (22 August to 6 September 2024)

The instruction interpreter, reference classifier, hierarchical encoder and compressed student model were integrated into one pipeline. The 61 unseen instruments were used for the first time on 22 August. The end-to-end results (CLS-DD-04, 6 September 2024) were as follows.

| Measure | Target | Result |
|---|---|---|
| Exact application of amendment instructions | at least 97% | 97.4% |
| Obligation-level change detection, micro-F1 (compressed model) | at least 0.92 | 0.921 (0.932 for the uncompressed teacher) |
| Cross-reference attribution | precision at least 0.60 at recall at least 0.90 | precision 0.66 at recall 0.90 |
| GPU memory | at most 16 GB | 9.2 GB |
| 95th-percentile latency | at most 4 s per page | 3.4 s |

Every target was met, and R&D concluded on 6 September 2024.

### 5.8 Outcome

The project delivered its advance. The system applies 97.1% of instructions correctly on the 412-instruction evaluation set (97.4% in end-to-end validation), against a measured baseline of 74.3% (51.2% on the compound and ordinal subset). It detects obligation-level change at micro-F1 0.921 in a model that runs in 9.2 GB, against 0.81 for a 512-token encoder, and it attributes cross-reference effects at precision 0.66, against 0.11 for full closure. The principal knowledge generated is that (i) span selection with explicit occurrence enumeration, not generation, is needed for faithful application of ordinal instructions; (ii) whether a reference transmits change is determined by its semantic type, not by graph distance; (iii) condition-aware pooling over a clause hierarchy preserves exceptions that truncation loses; and (iv) distillation must treat the reference classifier separately to retain calibration.

### 5.9 Project boundaries

**Start.** R&D began on 16 October 2023, with the fixing of targets and baseline measurement (CLS-DD-01).

**End.** R&D ended on 6 September 2024, when end-to-end validation showed the targets had been met (CLS-DD-04).

**Excluded activities.** The following are not R&D, and the time and costs attributable to them are excluded from the apportionments in section 06: design and build of the Statute Watch interface and alerting; integration with customer systems and single sign-on; content operations (document collection, tagging and quality review); sales, marketing and customer support; production deployment, scaling, monitoring and incident response after 6 September 2024; and commercial planning for the product roadmap.

### 5.10 Competent professional statement

The work was directed by Dr Anneliese Brandt, who holds a doctorate in computational linguistics and has ten years' experience of natural language processing, including four years extracting information from legislation. She was supported by Rhys Ottoway, CTO, who has seventeen years' experience in software engineering. In their judgement, formed at the time and recorded in the sprint review minutes, a competent professional in the field could not have resolved the uncertainties in section 5.5 from the published literature and available tools, and the project sought an advance in science and technology as defined in the DSIT Guidelines.

### 5.11 References

- Beltagy, I., Peters, M. and Cohan, A. (2020). Longformer: the long-document transformer.
- Dettmers, T. et al. (2022). 8-bit matrix multiplication for transformers at scale.
- Devlin, J. et al. (2019). BERT: pre-training of deep bidirectional transformers for language understanding.
- Frantar, E. et al. (2023). GPTQ: accurate post-training quantization for generative pre-trained transformers.
- Hinton, G., Vinyals, O. and Dean, J. (2015). Distilling the knowledge in a neural network.
- Jacob, B. et al. (2018). Quantization and training of neural networks for efficient integer-arithmetic-only inference.
- Myers, E. (1986). An O(ND) difference algorithm and its variations.
- Raffel, C. et al. (2020). Exploring the limits of transfer learning with a unified text-to-text transformer.
- Veličković, P. et al. (2018). Graph attention networks.
- Vinyals, O., Fortunato, M. and Jaitly, N. (2015). Pointer networks.
