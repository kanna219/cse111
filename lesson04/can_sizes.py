import math

def main():
    # picnic = compute_cost_efficiency(6.83, 10.16)
    # tall = compute_cost_efficiency(7.78, 11.59)
    # two = compute_cost_efficiency(8.73, 11.59)
    # two_five = compute_cost_efficiency(10.32, 11.91)
    # cylinder = compute_cost_efficiency(10.79, 17.78)
    # five = compute_cost_efficiency(13.02,14.29)
    # sixz= compute_cost_efficiency(5.4, 8.89)
    # eightz_short = compute_cost_efficiency(5.4, 8.89)
    # ten = compute_cost_efficiency(15.72, 17.78)
    # two_eleven = compute_cost_efficiency(6.83, 7.62)
    # threeoo = compute_cost_efficiency(7.62, 11.27)
    # threeothree = compute_cost_efficiency(8.1, 11.11)

    print(f"#1 Picnic {compute_cost_efficiency(6.83, 10.16):.2f}")
    print(f"#1 Tall {compute_cost_efficiency(7.78, 11.59):.2f}")
    print(f"#2 {compute_cost_efficiency(8.73, 11.59):.2f}")
    print(f"#2.5 {compute_cost_efficiency(10.32, 11.91):.2f}")
    print(f"#3 Cylinder {compute_cost_efficiency(10.79, 17.78):.2f}")
    print(f"#5 {compute_cost_efficiency(13.02,14.29):.2f}")
    print(f"#6Z {compute_cost_efficiency(5.4, 8.89):.2f}")
    print(f"#8Z {compute_cost_efficiency(5.4, 8.89):.2f}")
    print(f"#10 {compute_cost_efficiency(15.72, 17.78):.2f}")
    print(f"#211 {compute_cost_efficiency(15.72, 17.78):.2f}")
    print(f"#300 {compute_cost_efficiency(7.62, 11.27):.2f}")
    print(f"#303 {compute_cost_efficiency(8.1, 11.11):.2f}")

def compute_volume(radius, height):
    volume = math.pi * radius**2 * height
    return volume

def compute_surface_area(radius, height):
    surface_area = 2 * math.pi * radius * (radius + height)
    return surface_area
 
def compute_cost_efficiency(radius, height):
    volume = compute_volume(radius, height)
    surface_area = compute_surface_area(radius, height)
    cost_efficiency = volume / surface_area
    return cost_efficiency

main()