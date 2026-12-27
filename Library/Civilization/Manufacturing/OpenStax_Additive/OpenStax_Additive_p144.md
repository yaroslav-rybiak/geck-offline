OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 144
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
Figure 7.7 This Siemens software can drive multiple printer heads along five axes, and incorporate multiple types of
manufacturing in one design. Simulation is an important component prior to the build to understand sequence, timing,
and overall process. (credit: “NX Cam Hybrid Additive Manufacturing” by Siemens PLS Software/Flickr, CC BY-ND 2.0)
Part optimization: The insights gained from process simulation can also be used to identify important mechanical
properties of the part to be printed. Part deformation is one of the key factors you are able to simulate, and provides an
accurate representation of how a 3D printed part will deform after being printed. Additionally, the temperature gradient
of a printed part can be simulated to help identify areas where mechanical properties may be affected. Since this
simulation can be quicker than the full deformation simulation, it is useful for locating places where deformation may
occur.
Support Structures: Support structures, generally, are needed when a part has overhanging features that are not
supported by anything below them. These structures are usually printed at different settings (density, infill, etc) than the
actual part, and are constructed so that they are easily removed from the final printed part. Most build simulation
software will automatically generate supports based on the overhanging features of the part. The need for supports also
varies from printer to printer, with some machines being capable of printing larger degree overhangs without any
support structures. It is important to determine your printer’s capabilities before including support structures in your
prints. This can be done with a number of “overhang tests” that can be found online. While including support structures
will increase a part’s build time, and results in additional post-processing steps, it may be necessary to ensure that a part
is properly printed.
