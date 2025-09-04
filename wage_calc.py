"""
Author: Arlo Virta
Date: 2025-09-03
Description: Calculates net wage based on a wage rate, overtime coefficient, hours worked, and overtime hours worked
"""

wage_rate = 15.34
overtime_coefficient = 1.5

hours_worked = 40
overtime_worked = 10


gross_wage = (hours_worked * wage_rate) + (overtime_worked * wage_rate * overtime_coefficient)

print(f"Gross calculated wage from {hours_worked:,} hours worked, {overtime_worked:,} hours overtime worked (at a {overtime_coefficient}x rate), and a wage rate of ${wage_rate:,.2f}/hr is ${gross_wage:,.2f}")