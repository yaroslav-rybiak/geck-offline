OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 85
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
In this chapter, we define three distinct categorizations of design as it relates to AM:
• Direct Part Conversion
• Modified for Additive Manufacturing (MfAM)
• Design for Additive Manufacturing (DfAM)
Direct Part Conversion is defined as the exact AM reproduction of an existing design. No modifications are made to the
part design as the goal is to reproduce a part that is traditionally made with existing fabrication methods. This technique
is common with parts that have quick fabrication needs, parts that are 3D scanned to be reverse engineered, or legacy
parts that cannot be sourced or redesigned without significant re-certification challenges.
Modified for Additive Manufacturing (MfAM) entails slightly modifying features of an existing design so that the part
may be fabricated more easily and/or cost effectively with an AM process, without significantly altering the design intent.
This approach often targets features that require support structures to reduce post-processing of the AM part or
features that may lead to build failure (e.g., thin walls).
Design for Additive Manufacturing (DfAM) involves the complete re-architecting of design intent to create a new
product from scratch that can only be manufactured using AM. This type of approach often leads to subsystem redesign
as opposed to component (re)design occurring in MfAM or Direct Part Conversion. It is important to note that when
DfAM is correctly applied, a designer would also include aspects of MfAM in the design.
It is incredibly important to distinguish between these types of definitions as each requires significantly different levels
of a) certification requirements b) non-reoccurring labor expense for design c) design cycle times d) mechanical testing
costs e) software investments.
Modifying Parts for AM Design (MfAM)
As direct part conversion does not permit any design changes, let us first examine MfAM. It is a common and natural
inclination of many companies that are transitioning a part’s manufacture from conventional to AM, to dip a toe in the
water by the way of MfAM. As opposed to completely overhauling a part design, Parts are transitioned from a
traditionally manufactured component to AM. Modifications are made to a part so that it can be fabricated with an AM
process successfully and most cost effectively while concurrently matching original design intent.
AM processes can individually be quite different and the MfAM approach may also be different. As such, let us consider
four different AM processes when applying MfAM. These AM processes are:
• Metallic Laser Powder Bed Fusion (PBF)
• Metallic Direct Energy Deposition (DED)
• Polymer Material Extrusion Additive Manufacturing (MEAM)
• Polymer Selective Laser Sintering (SLS)
AM Features
AM feature modifications are unique depending on the specific AM process used. Table 4.6, highlights rules of thumb for
AM feature modifications needed to fabricate AM parts successfully.
Metal | Polymer
PBF | DED | FDM | SLS
Change holes and cavities in Z
axis to a teardrop profile to
avoid support material
All structure needs to be
accessible for subsequent
machining operations
Avoid sharp corners in
favor of large radii
Avoid sharp
corners in favor of
large radii
To reduce support material,
change 90 degree features to
self -supporting chamfers
Minimize the amount of
material to be machined
Change holes and
cavities in Z axis to a
teardrop profile to avoid
support material
Avoid thick to thin
wall transition
areas
Table 4.6
