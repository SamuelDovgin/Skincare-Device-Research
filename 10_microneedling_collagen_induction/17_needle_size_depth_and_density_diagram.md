# Needle size, depth and density: the paired diagram

*October 14, 2026. [Open the new needle-density diagram](needle_density_diagram.html). The interface adapts the local Tria fractional-laser simulator's skin cross-section and dot-map layout to mechanical needle channels. It shares the existing microneedling exposure math; it does not equate needling with thermal laser injury.*

**Width, depth and density are separate geometric dimensions.** The new view lets you see larger circles at the same event density, longer channels at the same surface density, and more overlapping circles as density increases. The top-view plane can move deeper into the skin to show only channels reaching that level.

[Full passes/time exposure lab](coverage_depth_visualizer.html) · [M8S session plan](index.html#doc14) · [Dr. Pen models](index.html#doc16) · [Source log](source_docs/needle_diagram_2026-10-14/resource_log.txt)

## What the two diagrams show

| View | Meaning | Important limit |
|---|---|---|
| Skin cross-section | Projected constant-width channels and sampled endpoints through illustrated layers | Projects centers in a 2 mm-wide, 0.1 mm-thick strip; not every puncture in a cm² and not a histology section |
| Square puncture map | Circles for individual modeled channel events in a 1, 2, 5 or 10 mm square | Finite independent random-site sample; real arrays and movement can produce tracks/clusters |
| Depth-plane map | Only sample events whose assumed endpoints reach the selected depth | Actual/nominal bounds are illustrative, not a calibrated M8S confidence interval |
| Optional shaft outlines | A size reference around the channel circles | Shaft size is not asserted to equal the eventual tissue-channel size |
| Layer bars | Mean modeled channel footprint across each illustrative layer's thickness | Not percent cells destroyed, collagen remodeled or pigment removed |

The Tria reference was visually inspected at its L3 preset. Its side-by-side anatomical view and surface map were reused as a layout idea. No laser beam widths, energies, thermal depth coefficients or efficacy ratios were imported. [Preserved reference screenshot](source_docs/needle_diagram_2026-10-14/tria-diagram-reference.png). [[1]](../03_fractional_laser_resurfacing/beam_coverage_simulator.html)

## Controls and useful comparisons

1. Leave density fixed and change **shaft diameter**. The channel width changes by the selected channel/shaft ratio, so circles and projected side columns widen without adding event centers.
2. Change the **channel/shaft ratio** to see the uncertainty in translating a steel dimension into a tissue footprint. The default 40% is simply an assumption, not an observed elastic-recovery coefficient.
3. Change **nominal depth**. Surface circle positions and width stay the same at positive depths; endpoints extend or retract. At zero depth the model yields zero channels.
4. Move **map depth** below the surface. The number of channels reaching that plane declines according to the assumed depth distribution.
5. Add **pins, complete sweeps or stroke rate** at fixed movement. More channel events appear. Slower translation or greater lane overlap also increases event density in this fixed-pass model.
6. Switch to **manual channel-event density** to compare sparse/dense fields without claiming a device calibration. That mode disables movement controls so density is not counted twice.
7. Zoom the map between **1 mm and 1 cm square**. The size and event count refer to the actual displayed physical area, with density kept constant.

For elapsed-time scenarios, use the [full exposure lab](coverage_depth_visualizer.html). Its pass/time identity prevents multiplying independently specified passes and elapsed time. The new diagram deliberately focuses on density, dimensions and spatial intuition. [[2]](index.html#doc12)

## Equations and units

In movement mode:

**D = n × f × P × q / [v × W × (1−o)]**, in channel events/cm².

Here n is pins/stroke, f is strokes/second, P is complete area sweeps, q is the assumed penetrating fraction, v is translation in cm/second, W is effective swath in cm, and o is lane-overlap fraction. The width input is converted from mm to cm. Displayed gear levels do not provide f; the user supplies a documented rate or an explicit assumption.

The diameter relation is **δ = shaft diameter × ratio/100**, in µm. The default 250 µm shaft and 40% ratio give 100 µm channels. No selected pin count automatically changes shaft gauge, channel diameter or actual penetration.

For a circular constant-width channel, **a = π(δ/20000)² cm²**. Under independent uniform random-site placement, the surface union benchmark is **C = 1−exp(−D·a)**. Raw summed channel areas may overlap; C remains bounded by 100%. This describes projected channel geometry, not the area of permanent injury.

The equal-square-grid pitch reference is **10/√D mm** when D is positive. It is an area-per-event spacing illustration, not a measured nearest-neighbor distance for the random field or cartridge pin spacing.

For a map of side L mm, **map area = L²/100 cm²**, and expected count is D times that area. A 2 × 2 mm square is 0.04 cm²; a 10 × 10 mm square is 1 cm². The displayed sample count is rounded to the nearest integer, so sparse or small fields do not exactly reproduce the continuum density.

For the cross-section projection, **2 × 0.1 mm = 0.2 mm² = 0.002 cm²**. Its event count is separately generated from D times that strip area. It is a finite-thickness projection of channel centers; cylinder/slice-intersection histology is not modeled.

## Depth model and what “at a plane” means

Endpoint depths are independently uniform between **lo = nominal×low** and **hi = nominal×high**. The probability of reaching plane z is one below lo, decreases linearly through the band and is zero above hi. Equal bounds give a deterministic endpoint. The analytic depth-plane benchmark substitutes **D×Pr(depth≥z)** for D.

The sampled map filters actual drawn endpoints against z. Sampled counts and finite-map area can differ from the analytic expectation; changing z does not rerandomize the sample. Width and nominal-depth changes also retain the event-center sequence. No efficacy target is associated with the depth-plane output.

Skin layers reuse the existing illustrative boundaries: stratum corneum 0–0.02 mm, viable epidermis 0.02–0.10 mm, papillary dermis 0.10–0.35 mm and reticular dermis 0.35–1.55 mm. These are drawing assumptions, not patient/site anatomy measurements. Width and depth in the cross-section share one physical scale; labels for thin layers live in the separate layer bars rather than inflating the tissue to fit text.

The human histology/TEWL pilot preserved in this archive supports maintaining uncertainty between dial settings and actual channels. It does not establish our shaft/ratio, depth distribution or a Dr. Pen calibration. The earlier [evidence analysis](index.html#doc12) explains its small samples and reported-count inconsistency. The live PMC page returned a browser-check screen during this pass, so the prior unaltered archived XML was the durable source. [[3]](source_docs/clinician_2026-10-14/PMC7671250.xml)

## Finite map, overlap and rendering limits

Sites and endpoints use a deterministic seeded generator. Increasing event count appends sites to the existing sequence rather than moving all prior points. The map uses periodic edges: channel footprints crossing an edge wrap onto the opposite edge, consistent with the repeating square used for area calculations.

The teal circles are drawn with transparency so repeated footprints darken. The optional dashed shaft outlines are not included in footprint calculations. Raster area uses a 180×180 grid of pixel centers and counts points inside one or more projected disks. It reports the fraction with ≥1 hit and ≥2 hits separately. This is a finite pixel estimate, not an exact analytic integral; resolution is recorded in the export.

Above **12,000 events** in the selected drawing area, individual dots are not rendered and the map asks for a smaller view or lower density. It does not secretly cap the drawn dots while labeling them as a complete field. If the estimated raster workload exceeds **8 million cell visits**, raster area is omitted with an explicit message; the dot drawing and continuum benchmark remain available where the event limit permits. The cross-section also observes the event cap.

There are no anti-aliasing-based safety thresholds, forced enlarged dots or inferred “healing zones.” The code does not model spatial cartridge arrays, aligned track coincidence, angled/tapered channels, elastic closure, fluid delivery, thermal injury, infection, cell death, clinical benefit or a safe endpoint.

## Evidence classes and defaults

| Input or source | Class | Interpretation |
|---|---|---|
| Tria diagram layout | Local interface reference | Side-by-side skin and map views; no laser physics imported |
| 18 pins | Existing working cartridge configuration | Verify actual M8S cartridge; no assumed shaft-gauge measurement |
| 120 Hz, 2 sweeps, 2 cm/s, 8 mm swath, 20% overlap, 100% penetrating events | Illustrative arithmetic scenario | Gives 3,375 channel events/cm²; not an optimized or measured session |
| 250 µm shaft, 40% ratio | Illustrative width sensitivity inputs | No verified needle diameter or tissue footprint for the selected pen |
| Nominal 0.5 mm; low/high 0.5/1.3 | Illustrative uncertainty scenario | No statistical or device calibration |
| Skin boundaries and constant-width vertical channels | Illustrative anatomy/geometry | Simplifies spatial interpretation, not histologic prediction |
| Human histology source | Primary human observation, reused | Motivation for uncertainty; does not supply new coefficients |
| Setterfield counting example | Source-derived arithmetic benchmark | Supports density dimensions/direction; not a validated channel model [[4]](index.html#doc13) |

## Verification

The new pure model is tested for density/width/depth independence, pin/pass scaling, zero/nano limits, deterministic nested samples, map units/caps, depth-plane filtering and periodic raster behavior/convergence. The existing full model tests remain applicable. Browser verification checks desktop/mobile and served/offline modes, controls, diagrams, error recovery, exports and source/navigation links.

[Verification report](data/needle_diagram_qa_2026-10-14.json) · [Model/source research log](source_docs/needle_diagram_2026-10-14/resource_log.txt)

## Sources

1. [Local Tria / fractional-laser simulator](../03_fractional_laser_resurfacing/beam_coverage_simulator.html) — ND01; viewed at Tria L3, layout reference only.
2. [Existing microneedling model specification](index.html#doc12) — ND02; density/depth equations and evidence classes, reused.
3. [Sasaki human histology/TEWL source XML](source_docs/clinician_2026-10-14/PMC7671250.xml); [primary PMC page](https://pmc.ncbi.nlm.nih.gov/articles/PMC7671250/) — ND03; unchanged prior capture, no new M8S calibration.
4. [Setterfield analysis and p.58 arithmetic crosswalk](index.html#doc13) — ND04; user-supplied book integration, density counting benchmark.
5. [Needle-diagram research log](source_docs/needle_diagram_2026-10-14/resource_log.txt) — source status, assumptions, code/artifact provenance and checksums.

[Open the diagram](needle_density_diagram.html) · [Full exposure lab](coverage_depth_visualizer.html) · [M8S plan](index.html#doc14)
