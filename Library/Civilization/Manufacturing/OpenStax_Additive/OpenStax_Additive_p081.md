OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 81
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
analysis tools prefer CAD or .STEP type files. STEP, which stands for STandard for the Exchange of Product Data file, is a
text file that contains three-dimensional model data in a standard format.
Fortunately, optimization programs such as ParaMatters and MSC Apex run the FEA simulation as a part of the
generative design process and then automatically apply smoothing for better model resolution. MSC Apex, for example,
has aimed to rebuild the optimization platform in such a way that it intelligently smooths surfaces within a CAD
environment to yield high-fidelity export options. Once the designer and structural engineer have agreed on the design
concept, and the optimized model quality is acceptable, the part must be prepared for fabrication. A .STL file (or
compatible build set up file such as .STEP or .3MF) is created and imported into build
Build Preparation
Step 2 of the AM Design Workflow is a digital build plan that prepares the part for fabrication in the AM machine. A build
plan specifies the orientation and layout of the part(s) on the build platform, including layer thickness, support
structures (if needed), and the toolpath for each layer. See Figure 4.5 for examples of build plans.
Often the build plan is fulfilled by a manufacturing engineer, but it is important for design engineers to be aware of the
implications of the build plan on the AM part being produced. Build orientation and layout decisions will impact:
• Build time and material utilization
• Build height and number of layers
• Surface roughness, including staircasing, which is a regular interruption in the part surface that looks like a
staircase.
• Thermal cycling and residual stresses
• Microstructure and mechanical properties
• Post-processing (e.g., support removal)
AM build plan software is in development with most of the large commercial 3D CAD companies.
Figure 4.5 In the preparation step, the designer can choose to display and adjust the entire build, including the
supports. In this example from Flashforge, a simple interface allows the user to control which supports to display. The
two Benchy (boat) examples that lie flat require no extensive supports, but the one that is tilted upward at an angle
requires supports to print in that orientation. (credit: Modification of
“Flashforge_Dreamer_FlashPrint_#3DBenchy_Screenshot_GCode_preview” by Creative Tools/Flickr, CC BY 2.0)
Build Orientation and Nesting
In the build plan, it is critically important to understand how AM part orientation and nesting can influence part cost. In
general, the more parts one can nest in the build volume, the less costly the parts become. In a similar fashion, the
shorter the build height and the less sacrificial support material required, the less costly parts become. The less time the
laser/extruder is active during the build process and more minimal support structures thus post-processing steps are,
the less costly parts become.
With the above general cost considerations in mind, there are also a number of process specific build preparation rules
of thumb.
The table below highlights the differences in how build preparation can be different relative to the type of AM process.
Note that these are general guidelines and that each type of AM machine and material combination can have special
requirements that limit or enhance design freedom.
