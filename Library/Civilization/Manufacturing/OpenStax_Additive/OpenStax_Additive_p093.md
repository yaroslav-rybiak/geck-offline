OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 93
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
superior surface finished parts than conventional DED machines. This process approach allows for the AM part to exhibit
machined finish across all surfaces of the part if desired. Traditional DED machines require a part to be milled after a part
is produced and removed from the chamber.
The upside to using a hybrid DED process is the absence of a post-process milling operation and the avoidance of tooling
setups for secondary milling operations. This allows for faster throughput of the overall AM fabrication cycle. However,
the downside to this approach is the added complexity of programming requirements for a hybrid DED process and
hybrid DED machines are typically smaller in build envelope compared to conventional DED machines due to the added
complexities of the hybrid machine. The catch-all nature of the process also precludes the part from going through a
stress relief cycle or heat treatment before machining, which can be problematic for final dimensions staying in
tolerance.
Also, both hybrid and conventional blown powder DED machines offer the capability of a tilt table for the base plate,
thereby allowing 5 axis manipulation of the baseplate. This is a significant advantage from a design standpoint. Recall
that all DED machines produce geometry without support material. By fabricating a DED part on a machine with a tilt
table, this allows for part features to be designed parallel to the baseplate thereby allowing the part to shift planes
during fabrication. With this approach, designers will inherently have more design freedom and not have to design
wasteful sacrificial support structure to stabilize part features during printing.
Wire Fed vs Blown Powder DED
DED systems have different deposition rates and use different material feedstocks (wire vs. powder), which have
implications on design and post-processing. This allows for flexibility if a part need be constructed in freeform or have
features added in a repair or modification scenario.
Typically, large scale systems deposit a thick melt puddle in scale and are wire fed. From a design perspective, if a part
needs to have features less than .39 inches (10mm) thick, then recognize that these features would be difficult to
produce using large scale wire DED systems without post-process milling operations. In addition, due to the relative
thickness of the melt puddle, note that sharp transitioning, overhanging features are problematic to produce with wire
fed DED systems.
However, there is an upside to large scale AM DED wire fed systems. For these larger metal components, DED may be the
only answer. In Figure 4.11, nearly 400 lbs of material was deposited to make the 7-foot boom on this mini excavator. The
boom was built vertically; so, the substrate was not integral to the structure. Holes were designed to be self-supporting,
and the geometry was hollowed out and symmetric to mitigate warping during the build. After deposition, only the
mating interfaces had to be machined at the connection points. “The 7-foot-long, 400 lbs. ‘stick’ was printed entirely of
low-cost steel on the Wolf Robotics Wolf Pack printer in only 5 days.”
Features of this build included:
• “Throw Away” build substrate
• Hollow symmetrical structure mitigated distortion
• Holes designed with “tear drop” shape to accommodate self-supporting angle of DED process
• Minimal machining (i.e., mating surfaces)
