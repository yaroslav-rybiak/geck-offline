OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 58
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
3.2 Metallic Materials
Learning Objectives
By the end of this section, students will be able to:
• Describe the range of engineered metallic materials available for AM.
• Describe the means of preparing and processing those materials for use in AM applications.
Over 100 different alloys are either commercially available or have been proven in the laboratory as suitable for AM.
These alloys cover all the primary classes, with many being available for multiple processes, as summarized in Table 3.5.
The majority of alloys currently used in AM were originally developed for casting, welding, or wrought (sheet, plate,
forging, extrusion) processes for two reasons:
1. Using an alloy with a known chemistry and characteristics reduces the risk of unforeseen metallurgical issues, such
as brittleness or corrosion issues.
2. It can be difficult to build a material supply chain for a new alloy. Hence, most of the alloys are similar or identical to
existing ones, and are already produced as a wire, powder, or foil for another market.
This situation will change in the future as the AM industry grows and more alloys are developed. Note that the
mechanical properties, cost, and other characteristics for a given alloy class can range widely; consulting a current
comparison guide will be necessary. Relative cost is often expressed in terms of per kg, so in some cases the use of a
lower density but higher cost alloy can be less expensive, keeping in mind that metal feedstock cost may only represent
10%-50% of the final part cost.
While most alloys are characterized by their composition, density, and mechanical properties, two other characteristics of
importance to AM are weldability and heat treatment. Weldability is important because many AM processes are fusion
processes, that involve melting the alloy and fusing it to the previous layers through solidification. Fusion based AM
processes are often described as either ‘making the part by welding’ or ‘making the part by micro-welding’. Heat
treatment is important because certain alloys require a specific heat treatment to obtain optimum properties.
Heat treatment
These primary types of heat treatment are below, with the percent of melting point referring to the absolute melting
point in K:
1. Stress-Relief – This is used for most alloys which undergo a fusion process to eliminate residual stresses that can
lead to distortion, decreased fatigue lives, or reduced corrosion resistance. It generally takes place between 30%
and 40% of the melting point. This is often performed on parts made using fusion AM prior to removing it from the
build plate.
2. Annealing – This is used in austenitic (3xx series) stainless steels, copper alloys, and a variety of Al, Co, Ni, Co, Fe,
and refractory alloys. The primary goal is to provide a more stable microstructure for a better balance of mechanical
properties and corrosion resistance. Annealing temperatures are generally between 50% and 60% of the melting
point
3. Austenize, Quench, and Temper – This is primarily used in alloy steels, tool steels, martensitic (4xx series) stainless
steels, and some titanium alloys. It involves heating the material to around 60% of its melting point (austenize),
rapidly cooling it (usually a water or liquid quench), and then reheating to around 300C (tempering) to remove
brittleness.
4. Solution Anneal, Quench, and Age – This is most commonly used for aluminum alloys, PH (Precipitation Hardening)
stainless steels, Ni alloys, some Cu alloys, Mg alloys, and some Ti alloys. It involves heating an alloy to around 90% of
its melting point (Solution Anneal), rapidly cooling (Quench), and aging at around 25% of melting point to
precipitate out phases that strengthen alloys, hence why it is referred to as precipitation hardening.
The actual temperatures, times, heating and cooling rates for any alloy often need to be quite closely controlled. Since
the overwhelming number of alloys used in AM were previously developed for casting, wrought, and welding
applications, the optimum heat treatment for the same alloy used for AM may be different. It should also be noted that
the rapid (generally liquid) cooling in some of the heat treatments can induce residual stresses, distortion, and even
cracking.
Another thermal treatment often used in conjunction with AM is hot isostatic pressing (HIP). This consists of heating
the material to around 50% of its melting point while under extremely high pressure (100MPa – 200MPa) in Ar gas for 2
to 8 hours, then cooling back to room temperature. The purpose is to close any discontinuities (pores, lack of fusion, or
cracks) in the interior of the part. HIP is not effective for discontinuities that are open to the surface. Also, the presence
of an inert gas in a pore (such as that which may become trapped during AM processing in and Ar atmosphere) may also
