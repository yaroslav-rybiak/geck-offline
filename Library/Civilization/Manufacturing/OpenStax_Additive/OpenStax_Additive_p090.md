OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 90
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
results to advise and correct future designs and process simulations.
4.2 Design Optimization: Implementation while Considering Build
Constraints
Learning Objectives
By the end of this section, students will be able to:
• Understand design nuances of powder bed fusion AM processes.
• Learn a number of different types of AM features used to lighten designs and add more functional efficiency.
• Describe the nuances of directed energy deposition AM processes.
AM provides a vast amount of design and manufacturing opportunities, and there is an abundance of tools and
programs to help. But there is much development yet to take place in the industry, which creates unique challenges for
optimizing the performance of AM parts. This section provides additional guidelines and strategies for overcoming
specific build process constraints and achieving the most optimal designs. It demonstrates how to leverage both MfAM
and DfAM skills at the same time for greater success.
Internal Passageways
When designing for AM processes such as PBF, binder jet, or polymer SLS, one of the major benefits of AM is the ability
to create internal passageways, or open cavities that pass through the inside of the part. However, there are some
nuances when designing these types of features. For example, AM PBF creates walls that are inherently rough. If the
internal passageway needs to be smooth, expect to add cost with a post-processing step to smooth out the
passageways. And even with the extra post-processing costs, don’t expect mirror finish smooth surfaces like those of
machined parts.
Also for processes that require support material, the profile of an internal circular channel will most likely need to be
MfAM’d so that it is self-supporting during the fabrication process. If support structures are left in the passageways, they
may be difficult (or impossible) to remove and will impede the flow through the internal passageway. Note that
redesigning internal passageways is not as much of an issue with polymer SLS and binder jet, where the powder alone is
supportive enough without excessive solid support structures.
Complex Sweeps and Surfaces
With AM, geometries don’t need to be made using simple extrude, sweep, and revolve commands found in traditional 3D
CAD software methods. Complex curves and surfaces can be used to generate unique geometries and organic shapes;
provided designers know how to use the tools to create these structures.
It is important to maintain the orientation of the internal passageway, which is a diamond shape, so that it remains selfsupporting as discussed in the previous section. Otherwise, the interior may need support structures which will be
impossible to remove.
A Cellular feature, or type of mechanical structure that repeats a specific structural pattern, in order to offer a
lightweight design solution. These repeating patterns encompass 3D or 2D space and are adjusted to accommodate
different loading conditions. Of cellular features, two of the most common found in DfAM are honeycomb structures and
lattice structures.
Honeycomb structures follow a form of biomimicry which draws inspiration from bee honeycombs. These types of
structures are typically used in the aerospace industry made from metal or composite to form a core.
“Lattice structures are topologically ordered, three-dimensional open-celled structures composed of one or more
repeating unit cells. These cells are defined by the dimensions and connectivity of their constituent strut elements, which
are connected at specific nodes”. (L. Hao, et al., 2011). These types of structures fulfill specific stiffness requirements, and
simultaneously achieve weight reduction relative to bulk structure. An AM example is shown in Figure 4.9.
Creating honeycomb or lattice is becoming a very popular AM design engineer’s tool in the toolbox as these types of
features can be created in polymer SLS or Material Extrusion (FDM), as well as metal PBF and BJP technologies. However,
there remains some challenges in using these structures in a part that exhibits high loading requirements or stringent
inspection criteria.
