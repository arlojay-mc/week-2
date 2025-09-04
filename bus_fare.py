"""
Author: Arlo Virta
Date: 2025-09-03
Description: Calculates total bus fare by differing rates and usages
"""

regular_fare = 1.75
rush_hour_fare = 3.00

times_ridden_regular = 7
times_ridden_rush = 12


fare_total = times_ridden_regular * regular_fare + times_ridden_rush * rush_hour_fare

print(f"For {times_ridden_regular} rides at ${regular_fare:,.2f}/ride and {times_ridden_rush} rides at ${rush_hour_fare:,.2f}/ride, the total is ${fare_total:,.2f} this month")