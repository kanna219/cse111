"""
When you physically exercise to strengthen your heart, you
should maintain your heart rate within a range for at least 20
minutes. To find that range, subtract your age from 220. This
difference is your maximum heart rate per minute. Your heart
simply will not beat faster than this maximum (220 - age).
When exercising to strengthen your heart, you should keep your
heart rate between 65% and 85% of your heart’s maximum rate.
"""
age = int(input("What is your age? "))
print()
max_heart_rate = 220 - age
fastest_heart_rate = max_heart_rate * 0.85
slowest_heart_rate = max_heart_rate * 0.65
print(f"When you physically exercise to strengthen your heart, you should \nmaintain your heart rate between {slowest_heart_rate:.0f} and {fastest_heart_rate:.0f} \nbeats per minute.")