OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 89
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
Concept B appears to have an edge over the baseline design on paper, how long will it take to optimize for topology or
use generative design? On occasion the objective requirements provided by the VOC might be satisfied solely with
traditional fabrication methods. However, if they cannot be satisfied with traditional fabrication, then one must turn to
additive manufacturing.
Below is the process flow that takes digital definition from VOC 3D CAD definition all the way to inspection. Many types of
software exist at each of the steps of the digital chain.
The existing CAD will be assessed, FEA analysis run (within the optimization software), optimization applied, and then
additional analysis run on the optimization. The optimized design will be prepared for build. The build plan will be
simulated for build feasibility. The part will be built, and later inspection will provide empirical data to help the designer
understand how accurate their digital tools are, and design improvements that can be made in the future. What is most
important from a DfAM standpoint though, is the transition from CAD Definition to Topology Optimization (or Generative
Design).
Another DfAM nuance is applying systems-level thinking when using generative design tools. Designer’s concepts can be
used for part consolidation as well as making a structure lighter.
Figure 4.8 Using a generative AI process, a part can be optimized for weight while maintaining strength and shape.
(credit: “NX8 Simulation - Opt” Siemens PLS Software/Flickr CC BY ND 2.0)
Generative design offers a glimpse into the future direction of hardware design. Using AI inspired software to derive a
large number of design permutations will lead to faster product design cycles that are more optimized for the hardware
requirements.
The basic generative design or topology optimization workflow is:
1. Define retained bodies – in other words, volumes on the part that should not be optimized
2. Assign material type – this loads the property inputs for the optimization algorithms
3. Set load cases and boundary conditions – these are the forces or loads the part will see, and surrounding
boundaries that contain the part to a certain location in space
4. Set the objective – usually mass reduction
5. Set constraints such as volume fraction, model resolution, design speed, and manufacturing overhang angle
6. Optimize! Sometimes this can take hours or days depending on complexity and computing power
The digital chain is completed when the chosen design is input into build preparation software to create a build plan,
which is then run through a process simulation tool to assess buildability. Once deemed feasible to build, the part can be
sent to the machine to be built. After building, empirical results from inspection are then compared to simulated process
