OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 83
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
Approach | Metal | Polymer
PBF | DED | FDM | SLS
Consider exposure
sequencing of parts
to limit metal
spatter from
becoming
contamination of
adjacent part
downwind of the gas
flow
Avoid placing parts too
far apart while nesting to
minimize gantry travel
time
Pack as many parts
on a build sheet
possible to lower
unit costs
Pack as many parts in
the machine as possible
per build to avoid
powder recycling
inefficiencies
Nest mainly in X-Y
plane only, EBM
allows for limited 3D
nesting
Nest in X-Y plane only | Nest in X-Y plane
only
Nest in 3D space, no
support material
required
Table 4.4
Process Simulation
Once a build plan is established and the part build orientation and support generation strategy are defined, designers
need to understand if the actual fabrication process could produce issues due to common failures or issues specific to
the machine, material, or process. Even if everything is planned correctly, an issue in fabrication will not only waste time
and material, but could actually damage the machinery.
For example, with AM metallic processes, internal residual stress accumulates with quick heating of feedstock to melting
and cooling back to solid metal during AM fabrication. As a result, parts will tend to distort during and after printing and
after thermal post-processing. In addition, improperly designed support structures can delaminate from the build
platform during fabrication if too much residual stress accumulates. This is especially true with large titanium structures,
which have been known to distort and even crack during the build. If this happens during the powder bed laser process,
there is a significant risk of the powder recoater feature in the AM machine to collide with parts that have distorted and
separated from their respective support structure while printing, causing build failure. Therefore, AM Process Simulation
is used to help understand the effects of the AM process on the part geometry and its fabrication.
AM Process Simulation is the analysis of the complex AM machine and material interaction using 3D CAD software
specially designed to predict part distortion to parts during AM fabrication. Figure 4.6 highlights a process simulation
that allows precise control over which aspect of the build is being considered, including its relationship to other parts.
The simulator used here – by Siemens – accounts for collision avoidance with the laser deposition head.
Figure 4.6 AM Process Simulation Example. (credit: “NX CAM Hybrid Additive Manufacturing – Simulation and Machine
Support” by Siemens PLM Software/Flickr CC-BY-ND 2.0)
The distortion of features during an AM build depends on many factors such as the feature orientation, thick to thin
