OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 107
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
Most of the parts and materials used in the world are made using robust, repeatable processes with minimal postfabrication inspections. In industries where the consequences of failure can be high (aerospace, turbomachinery,
nuclear, medical, oil and gas, high-value costly to replace automotive), parts are often subjected to nondestructive
testing, which is process of inspecting components or assemblies for discontinuities, or differences in characteristics
without destroying the serviceability of the parts, to see if they contain any defects that would cause failure while in
service. Thus, the use of NDT to ensure freedom from defects that could cause in-service failure is integral to the
certification of many systems.
While more detailed definitions exist, for the purposes of this book, a defect is a discontinuity that may compromise the
ability of a part to meet design intent. While it can be expected that the above industries will continue to use NDT for AM
parts, the lack of long-term service history may cause other industries, such as automotive, to consider the use of NDT
until manufacturing and service history provides the data needed to eliminate it. One unique aspect of AM is that since
the parts are built in layers, the opportunity presents itself to inspect the part as it is built, known as In-Situ AM. Related
to this is the ability to gather and analyze significant amounts of data while a part is being built, which provides
unprecedented ability to perform Process Monitoring or Process Control while the part is being built.
Post-build NDT, often referred to as conventional NDT, is divided into volumetric and surface methods. Volumetric
methods look for discontinuities in the interior of a part or material, while surface methods look for discontinuities on
the surface of a part. Each of these methods have their own attributes, with surface methods generally considered more
critical. Surface discontinuities tend to have a greater impact on performance than subsurface ones due to higher stress
concentrations and the potential for crevice corrosion. It can be imagined one day, that in-situ NDT of AM may address
both volumetric and surface inspections. In the following paragraphs, each of the inspection technologies will be briefly
described with relation to AM, followed by an example.
Radiographic Inspection
This original method of NDT is almost exclusively used for volumetric inspections and dates back to the days of
Roentgen. It can be used for the full range of AM materials, and works by passing X-rays (although some systems use
Gamma rays or neutrons) through a part and onto a detector. Cracks and pores are found because they have less matter
to absorb the X-rays so more hit the detector. Inclusions (undesirable foreign material) are found because they either
absorb more X-rays (higher density) or fewer X-rays (lower density). General practice is that when more X-rays hit the
detector, the image is darker, and when fewer hit the detector, the image is brighter. It can be inferred that for a
discontinuity to be detected, it must be oriented so that it has some thickness in the direction of the X-ray beam. This
means that planar discontinuities, such as cracks, may be difficult to detect, unless one knows their preferred
orientation.
While photographic film was the preferred detector until the 1980s, more and more industries are now using digital
detectors to capture the image. These offer significant benefits in terms of time, sensitivity, and ability to analyze the
image. The most sophisticated, and expensive, radiographic method is known as computed tomography (CT). In this
method, the part is rotated while being continually exposed to the X-rays and the detector continually collects the data.
The data is then processed to generate a 3D reconstruction of the part. In addition to being used to detect and
characterize discontinuities, CT can also generate a solid model for comparison with the actual design. This extra
capability can be quite useful in AM to determine if a complex part with internal passages meets dimensional
requirements where conventional metrology would not be able to inspect.
For the purposes of this discussion, we will say the discontinuities of interest are pores, inclusions, and cracks.
Additionally, it is necessary to know whether internal passages are the correct distance from the surface of the part. A
series of radiographic shots, as shown below, could be used to look for pores and cracks, with a typical sensitivity being
2% of material thickness (thus if the part is 50mm thick, pores above 1mm across could be detected), and to provide
some information on the cooling channels. The use of CT, however, would provide the ability to determine the actual
geometry of the cooling channels and allow a digital comparison with the original model the part was built to. One
aspect of AM where complexity can be a hindrance is in performing radiographic inspections. Parts with a large number
for small features can have lots of noise around the edges of the features, making it difficult to interpret the
radiographic results.
