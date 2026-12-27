OpenStax · Introductory Statistics 2e · published 2023-12-13 · PDF page 650
https://assets.openstax.org/oscms-prodcms/media/documents/introductory-statistics-2e_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
Figure 12.21
Numerical Identification of Outliers
In Table 12.6, the first two columns are the third-exam and final-exam data. The third column shows the predicted ŷ
values calculated from the line of best fit: ŷ = –173.5 + 4.83x. The residuals, or errors, have been calculated in the fourth
column of the table: observed y value−predicted y value = y − ŷ.
s is the standard deviation of all the y − ŷ = ε values where n = the total number of data points. If each residual is
calculated and squared, and the results are added, we get the SSE. The standard deviation of the residuals is calculated
from the SSE as:
NOTE
We divide by (n – 2) because the regression model involves two estimates.
Rather than calculate the value of s ourselves, we can find s using the computer or calculator. For this example, the
calculator function LinRegTTest found s = 16.4 as the standard deviation of the residuals 35; –17; 16; –6; –19; 9; 3; –1;
–10; –9; –1 .
x | y | ŷ | y – ŷ
65 | 175 | 140 | 175 – 140 = 35
67 | 133 | 150 | 133 – 150= –17
71 | 185 | 169 | 185 – 169 = 16
71 | 163 | 169 | 163 – 169 = –6
66 | 126 | 145 | 126 – 145 = –19
75 | 198 | 189 | 198 – 189 = 9
67 | 153 | 150 | 153 – 150 = 3
70 | 163 | 164 | 163 – 164 = –1
Table 12.6
