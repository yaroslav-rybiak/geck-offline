OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 91
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
Figure 4.9 An example of a lattice structure. (credit: Modification of “Form 2 closed lattice” by Creative Tools/Flickr CC BY
2.0)
First, these features are difficult to produce with traditional 3D CAD software. On the other hand, they can be produced,
but should they be? Honeycombs, lattices, and other lightweight features are great for additive, but they can be difficult
to create and analyze in current tools. Software such as nTopology makes the process of creating cellular features easier
as they have approaches that generate the geometry in more efficient ways. The program easily computes and displays
complex lattices and organic structures.
The second challenge is structural evaluation. Just as creating these structures is difficult in 3D CAD, they are even harder
to mesh in FEA software. Simply exporting these types of structures into FEA software is a challenge. At a higher level,
structural analysts see every surface profile as ‘defect’ potential for a stress fracture. The rougher the surface, the higher
risk of failure, especially with high and low cycle fatigue conditions. With honeycomb, lattice or cellular features, the
designer exponentially increases the potential of premature failure if any significant load is passed through these types
of rough surface structures. On the other hand, as a way to increase heat transfer efficiency, that same increase in
surface roughness might be a desirable feature for complex heat exchangers composed of lattice.
The third challenge is inspection. If a part consists of many cellular or lattice features, how will it be inspected for
conformance to design intent in a cost-effective way? With the current state of inspection technology available, it would
be difficult to find an inspection method that could be used on these types of structures in a serialized production
environment.
From a design standpoint, if a designer were to use honeycomb, lattice or cellular features, the best approach would be
to place them in non-load bearing areas of structures to avoid the critical evaluation and software challenges described
above.
Isogrids
Isogrid features are stiffening ribs, typically triangular in shape, protruding from a surface at a defined distance from
the surface. These features have been used for several years in industry as a light weighting practice for CNC machining
and composite fabrication industries.
