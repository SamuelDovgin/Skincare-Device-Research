# Hypochlorous Acid: pH-Controlled Generation and Compatibility

*Created 2026-08-24. Updated 2026-11-10. This topic covers recipe planning, generator compatibility, and measurement.*

## Why this is now a separate topic

The archive's DIY-powder topic remains about cosmetic ingredients. This topic owns a different decision: whether a specific electrolysis generator can support a **manual-compatible, acidified-brine reference run** and whether the measured output is in the project’s pH/FAC calibration band.

The supplied PWPAM manual is deliberately kept separate. It calls its output sodium hypochlorite, specifies salt plus water, and gives cleaning-oriented concentration rows. It does **not** authorize vinegar, a pH target, or an HOCl facial-product workflow. Its manual record is preserved in the [PWPAM boundary note](index.html#doc3); it is not a recipe to modify. [[7]](../19_diy_topical_formulation/source_docs/pwpam_manual_2026-08-24_recipe-and-use.jpg)

## Short answer

1. **Only use the acidified-brine reference with a generator whose own manual expressly permits that chemistry.** A salt-only, proprietary-capsule, unknown, or PWPAM-type manual is a hard stop. Do not add vinegar before or after a salt-only run. Mixing hypochlorites with acid can release toxic chlorine gas. [[1]](https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/chemical-disinfectants.html)
2. **Base recipe** · 250 mL purified or distilled water, 1.50 g non-iodized salt, 0.63 mL vinegar, and 30 minutes. The planner opens with a **200 ppm FAC target and pH 4.50 target**. Its provisional timing calculation is `30 min × planned volume / 250 mL × target FAC / 200 ppm`. [[16]](https://www.amazon.com/dp/B08SMD6WRF)
3. **Timing depends on the selected recipe.** The documented mode uses the published 1 L anchors of 3/5/8/16/40 minutes for 40/60/100/200/500 ppm. Published batches varied. Measure final FAC and pH. The timer applies no wattage adjustment because the device documentation omits DC output power. [[2]](source_docs/eco-one-user-manual.pdf) [[4]](source_docs/stony-brook-eco-one-hocl-study-2021.pdf) [[8]](source_docs/FDA_510k_K180305_Hychloderm_0.01pct_HOCl.pdf) [[9]](source_docs/Zhang_2023_0.01pct_HOCl_blepharitis_RCT.pdf) [[11]](https://store.hocl.com/ecoone/) [[12]](https://ewco.com/system-ecoloxone)
4. **The market-median experimental recipe changes both salt and time.** The numerically disclosed facial/skin-spray subset has median pH **5.35** and median NaCl **0.06% w/v = 0.60 g/L**. Selecting it uses 0.60 g/L as generator feed and applies a **3.14× salt-time factor**, derived from a conductivity ∝ concentration^0.95 scenario. At 1 L/100 ppm the starting estimate is about 25.1 minutes. This assumes constant-voltage-like behavior and unchanged current efficiency, so measured FAC must calibrate the next batch. [[13]](data/hocl_market_ph_salt_2026-08-25.csv) [[14]](source_docs/IUPAC_2019_electrochemical_terminology_Faraday_law.pdf) [[15]](source_docs/Khalid_2020_electrolysis_parameters_NaCl_voltage_time.pdf)
5. **Use the two tools in order:** first the [generator & product-compatibility checker](product_compatibility_checker.html), then the [HOCl recipe & output guide](hypochlorous_acid_calibration_planner.html). Neither tool authorizes altering a completed chlorine-containing solution.
6. **November 10 batch record.** The user ran 250 mL for 30 minutes and estimated about 200 mg/L chlorine and pH 4.5 from strips. The chlorine strip’s free versus total reading is unverified. The planner uses the reading as a provisional timing input and assumes the same scaled ingredient amounts. The [batch table](index.html#doc1) records the earlier reproduction and Chloe review.

## Documents

| # | Rendered research page | What it answers |
|---|---|---|
| 01 | [Scaled recipe, time curve, and QC](index.html#doc1) | The default Amazon/Chloe observed-rate recipe, its volume-scaled ingredients and time calculation, the documented/market alternatives, and the measurement/QC boundaries. |
| 02 | [Generator and product compatibility](index.html#doc2) | How manual chemistry, reservoir materials, test range, pH method, and intended use determine whether the generic reference workflow applies. |
| 03 | [PWPAM manual boundary](index.html#doc3) | Why the supplied PWPAM salt-only cleaning unit is recorded separately and cannot enter the vinegar-based workflow. |

## Interactive tools

- [Skincare HOCl recipe developer](hypochlorous_acid_calibration_planner.html) — scales the 250 mL recipe, estimates timing from the latest batch, compares paired FAC and pH measurements, and exports the batch record.
- [Generator & product-compatibility checker](product_compatibility_checker.html) — exposes the manual, material, measurement, and intended-use gates before the planner is offered.
- [Rendered source manifest](../markdown-viewer.html?file=21_hypochlorous_acid_generation/source_docs/README.md) — primary manual images, official safety guidance, and the peer-reviewed source record.

## Calibration bands used here

| Result | Interpretation in this project | Next action |
|---|---|---|
| pH ≤ 3.0 or pH > 7.0 | Outside the user’s requested record envelope | Stop. Do not counter-adjust a completed batch. Review the manual and make no unapproved chemistry change. |
| pH > 3.0 and < 4.0 | Inside the broad envelope but below the cited working band | Stop/investigate. It is not a normal target or a skin/product approval. |
| pH 4.0–4.9 | Inside the exact manual's recipe expectation | Pair it with FAC and method quality; repeat a separate fresh batch before describing the process as repeatable. |
| pH 5.0–6.0 | Preferred overlap across the two archived vinegar-compatible manuals | Log the paired pH/FAC measurements. This remains a process observation, not an efficacy or safety certificate. |
| pH 6.1–6.5 | Plausible but outside the exact manual's 4–6 expectation | Recheck the method and repeat only through a fresh manual-compatible batch. |
| pH 6.6–7.0 | Outside the cited working bands | Investigate; do not add acid to the completed batch. |

## Scope boundaries

- Do not mix acid with an existing sodium-hypochlorite/bleach solution, PWPAM output, household cleaners, chlorine tablets, or ammonia-containing products. [[1]](https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/chemical-disinfectants.html)
- Do not infer that pH or an FAC strip establishes exact HOCl concentration, purity, stability, face safety, eye safety, skin compatibility, shelf life, or a disinfectant claim.
- Device materials matter: chlorine solutions can corrode metals, and the generator maker—not this tool—owns compatibility and warranty guidance. [[1]](https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/chemical-disinfectants.html)
- For skin or face-contact use, choose a finished, appropriately labeled product rather than treating this calibration lane as a substitute.

## Sources

1. [CDC, Chemical Disinfectants](https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/chemical-disinfectants.html) — chlorine chemistry, pH/speciation context, material cautions, and acid/ammonia mixing hazard.
2. [Eco One user manual](source_docs/eco-one-user-manual.pdf) — exact one-liter recipe and nominal FAC/time rows.
3. [Farah & Al-Haj Ali, 2021](source_docs/farah-al-haj-ali-2021-electrolyzed-water.pdf) — peer-reviewed 2 g/L salt + 5 mL/L vinegar preparation.
4. [Stony Brook Eco One study](source_docs/stony-brook-eco-one-hocl-study-2021.pdf) — measured batch pH/FAC values showing variability around the manual curve.
5. [HYPO 7.5 product manual](source_docs/hypo-7-5-product-manual.pdf) — separate larger-scale vinegar-compatible system and required final tests.
6. [CDC, Chlorine chemical-emergency fact sheet](https://www.cdc.gov/chemical-emergencies/chemical-fact-sheets/chlorine.html) — exposure and emergency context.
7. User-supplied PWPAM manual photographs — exact device identity, salt-only rows, coarse strip chart, and warning language; archived in the adjacent DIY topic as direct image records.
8. [FDA 510(k) K180305 Hychloderm summary](source_docs/FDA_510k_K180305_Hychloderm_0.01pct_HOCl.pdf) — primary regulatory record for a finished buffered 0.01% HOCl skin/wound solution; not evidence of home-batch equivalence.
9. [Zhang et al., 2023](source_docs/Zhang_2023_0.01pct_HOCl_blepharitis_RCT.pdf) — randomized trial using 0.01% topical HOCl in a specific adjunctive eyelid-hygiene protocol.
10. [Tran et al., 2021](https://pubmed.ncbi.nlm.nih.gov/33247899/) — facial-skin antisepsis comparison in which 0.01% HOCl did not outperform chlorhexidine; counterweight against treating the concentration reference as a universal efficacy claim.
11. [Official Eco One product page](https://store.hocl.com/ecoone/) — current one-liter production table through 500 ppm and manufacturer capacity/recipe context; accessed 2026-08-25.
12. [EWCO Eco One technical page](https://ewco.com/system-ecoloxone) — 500 mL / 200 ppm / 8-minute point and mains specification; accessed 2026-08-25.
13. [Market pH/NaCl disclosure ledger](data/hocl_market_ph_salt_2026-08-25.csv) — current product-level disclosures and median calculations; compiled 2026-08-25.
14. [IUPAC electrochemical terminology](source_docs/IUPAC_2019_electrochemical_terminology_Faraday_law.pdf) — charge/current/Faraday-law foundation for the time model.
15. [Khalid et al., 2020](source_docs/Khalid_2020_electrolysis_parameters_NaCl_voltage_time.pdf) — different-cell NaCl/voltage/time experiment supporting the conductivity exponent and its limitations.
16. User-supplied [Amazon PWPAM review capture](https://www.amazon.com/dp/B08SMD6WRF) and 2026-08-27 reproduction photograph. The [batch table](index.html#doc1) also records the 2026-11-10 run and strip estimates.
