OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 95
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
• Lincoln Electric
• EVOBEAM
• Prodways
• Gefertec
Manufacturers of blown powder large scale DED systems include:
• DMG Mori (hybrid)
• BeAM
• RPM Innovations
• Formalloy
• MAZAK (hybrid)
Manufacturers of blown powder small scale DED systems include:
• Optomec
• RPM Innovations
• Formalloy
Material Extrusion
Material Extrusion, commonly known as FDM, operates under very similar constraints as the other AM processes. While
the general golden rule to build at 45 degrees or steeper still applies, design for this process can be more lenient as the
support structures can be made to breakaway easily or in some cases, are liquid soluble. Much like other nozzle-driven
processes, the smallest feature size is constrained to the nozzle diameter. No feature can be made smaller than the width
of material laid. This makes complexity of the design, nozzle diameter dependent. This is important to keep in mind
when designing for a specific machine. Another important acknowledgement of nozzle diameter is how it will affect the
surface roughness. When building relatively small-scale parts, as Material Extrusion is often utilized for, the nozzle
diameter can impact surface roughness greatly. If a rough surface is problematic to the application, it should be
compensated for by inflating or adding stock to surfaces to have material removed later. Post-process material removal
can be done in a variety of ways such as a chemical bath for uniform smoothing, CNC machining of specific surfaces,
abrasive flow for passages, and so on. The exact process used to achieve surface smoothing goals should be planned for
specifically. Much like it should be in any AM processes.
4.3 AM Industry Design Challenges & Strategic Solutions
Learning Objectives
By the end of this section, students will be able to:
• Comprehend design challenges around software.
• Learn about alternative file formats to the .STL file.
• Acquire knowledge about adopting AM within industry.
• Understand the design maturity phases according to a maturity model.
As stated previously, a new technology does not come without its caveats. Successful designs in AM acknowledge and
address both technical and non-technical risks to implementation. This section discusses risks to design software users,
and development on the horizon to mitigate them. Also discussed is the cultural resistance to AM that impedes
adoption, and how to strategically address those. Phases of AM design maturity are defined and matched to a specific
design optimization technique.
Software Interoperability
From a design perspective, perhaps the largest challenge in industrializing AM revolves around the overall difficulty of
moving from a CAD concept to a software code that an AM machine can interpret. The software interoperability is
defined as the functionality of different programs to exchange information, share files and use the same protocols.
Within AM, this process flow path is what is known as the AM digital value chain. This digital value chain difficulty is
typically more problematic with metal PBF and DED processes as these processes can incur more thermal distortion,
require additional post-processing steps and cost more to fabricate. Therefore, the software landscape necessary to
perform all of these functions is convoluted.
The landscape of disparate software programs that don’t communicate well with each other is the result of many things,
from developers rushing products to the market, to lack of investment by private investors to evolve or maintain
products. This results in working with an assortment of Minimal Viable Product(s) (MVP). MVPs can leave consumers at
risk.
