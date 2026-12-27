OpenStax · Introductory Statistics 2e · published 2023-12-13 · PDF page 644
https://assets.openstax.org/oscms-prodcms/media/documents/introductory-statistics-2e_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
SIGNIFICANT LINEAR RELATIONSHIP (correlation) between x and y in the population.
DRAWING A CONCLUSION:
There are two methods of making the decision. The two methods are equivalent and give the same result.
• Method 1: Using the p-value
• Method 2: Using a table of critical values
In this chapter of this textbook, we will always use a significance level of 5%, α = 0.05
NOTE
Using the p-value method, you could choose any appropriate significance level you want; you are not limited to using
α = 0.05. But the table of critical values provided in this textbook assumes that we are using a significance level of 5%,
α = 0.05. (If we wanted to use a different significance level than 5% with the critical value method, we would need
different tables of critical values that are not provided in this textbook.)
METHOD 1: Using a p-value to make a decision
USING THE TI-83, 83+, 84, 84+ CALCULATOR
To calculate the p-value using LinRegTTEST:
On the LinRegTTEST input screen, on the line prompt for β or ρ, highlight "≠ 0"
The output screen shows the p-value on the line that reads "p =".
(Most computer statistical software can calculate the p-value.)
If the p-value is less than the significance level (α = 0.05):
• Decision: Reject the null hypothesis.
• Conclusion: "There is sufficient evidence to conclude that there is a significant linear relationship between x and y
because the correlation coefficient is significantly different from zero."
If the p-value is NOT less than the significance level (α = 0.05)
• Decision: DO NOT REJECT the null hypothesis.
• Conclusion: "There is insufficient evidence to conclude that there is a significant linear relationship between x and y
because the correlation coefficient is NOT significantly different from zero."
Calculation Notes:
You will use technology to calculate the p-value. The following describes the calculations to compute the test statistics
and the p-value:
The p-value is calculated using a t-distribution with n - 2 degrees of freedom.
The formula for the test statistic is | . The value of the test statistic, t, is shown in the computer or calculator
output along with the p-value. The test statistic t has the same sign as the correlation coefficient r.
The p-value is the combined area in both tails.
An alternative way to calculate the p-value (p) given by LinRegTTest is the command 2*tcdf(abs(t),10^99, n-2) in 2nd
DISTR.
THIRD-EXAM vs FINAL-EXAM EXAMPLE: p-value method
• Consider the third exam/final exam example.
• The line of best fit is: ŷ = -173.51 + 4.83x with r = 0.6631 and there are n = 11 data points.
• Can the regression line be used for prediction? Given a third exam score (x value), can we use the line to predict
the final exam score (predicted y value)?
H0: ρ = 0
Ha: ρ ≠ 0
α = 0.05
• The p-value is 0.026 (from LinRegTTest on your calculator or from computer software).
