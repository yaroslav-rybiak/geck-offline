OpenStax · Introductory Statistics 2e · published 2023-12-13 · PDF page 649
https://assets.openstax.org/oscms-prodcms/media/documents/introductory-statistics-2e_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
EXAMPLE 12.12
Problem
In the third exam/final exam example, you can determine if there is an outlier or not. If there is an outlier, as an exercise,
delete it and fit the remaining data to a new line. For this example, the new line ought to fit the remaining data better.
This means the SSE should be smaller and the correlation coefficient ought to be closer to 1 or –1.
Solution
Graphical Identification of Outliers
With the TI-83, 83+, 84+ graphing calculators, it is easy to identify the outliers graphically and visually. If we were to
measure the vertical distance from any data point to the corresponding point on the line of best fit and that distance
were equal to 2s or more, then we would consider the data point to be "too far" from the line of best fit. We need to find
and graph the lines that are two standard deviations below and above the regression line. Any points that are outside
these two lines are outliers. We will call these lines Y2 and Y3:
As we did with the equation of the regression line and the correlation coefficient, we will use technology to calculate this
standard deviation for us. Using the LinRegTTest with this data, scroll down through the output screens to find s =
16.412.
Line Y2 = –173.5 + 4.83x –2(16.4) and line Y3 = –173.5 + 4.83x + 2(16.4)
where ŷ = –173.5 + 4.83x is the line of best fit. Y2 and Y3 have the same slope as the line of best fit.
Graph the scatterplot with the best fit line in equation Y1, then enter the two extra lines as Y2 and Y3 in the "Y="equation
editor and press ZOOM 9. You will find that the only data point that is not between lines Y2 and Y3 is the point x = 65, y =
175. On the calculator screen it is just barely outside these lines. The outlier is the student who had a grade of 65 on the
third exam and 175 on the final exam; this point is further than two standard deviations away from the best-fit line.
Sometimes a point is so close to the lines used to flag outliers on the graph that it is difficult to tell if the point is between
or outside the lines. On a computer, enlarging the graph may help; on a small calculator screen, zooming in may make
the graph clearer. Note that when the graph does not give a clear enough picture, you can use the numerical
comparisons to identify outliers.
Figure 12.20
TRY IT 12.12
Identify the potential outlier in the scatter plot. The standard deviation of the residuals or errors is approximately 8.6.
