def main():
    sampled_list = [
        "Blue Spruce", "Engelmann Spruce", "Red Alder", "Blue Spruce",
        "Douglas Fir", "Black Hawthorn", "Engelmann Spruce", "Black Hawthorn",
        "Western Larch", "Mountain Hemlock", "Mountain Mahogany", "Blue Spruce",
        "Paper Birch", "Engelmann Spruce", "Douglas Fir", "Western White Pine",
        "Western Larch", "Black Hawthorn", "Limber Pine", "Grand Fir",
        "Mountain Hemlock", "Grand Fir", "Lodgepole Pine", "Western Hemlock",
        "Western Serviceberry", "Douglas Fir", "Whitebark Pine", "Chokecherry",
        "Black Cottonwood", "Quaking Aspen", "Douglas Fir", "Blue Spruce",
        "Ponderosa Pine", "Red Alder", "Black Cottonwood", "Douglas Fir",
        "Ponderosa Pine", "Water Birch", "Limber Pine", "Western Serviceberry",
        "Grand Fir", "Mountain Hemlock", "Water Birch", "Ponderosa Pine",
        "Chokecherry", "Limber Pine", "Western Serviceberry", "Western Larch",
        "Red Alder", "Western Red Cedar", "Western Red Cedar", "Grand Fir",
        "Engelmann Spruce", "Grand Fir", "Western Red Cedar", "Western Hemlock",
        "Western Larch", "Limber Pine", "Quaking Aspen", "Limber Pine",
        "Chokecherry", "Red Alder", "Water Birch", "Rocky Mountain Juniper",
        "Western Hemlock", "Lodgepole Pine", "Whitebark Pine", "Black Hawthorn",
        "Blue Spruce", "Mountain Hemlock", "Chokecherry", "Paper Birch",
        "Limber Pine", "Black Cottonwood", "Chokecherry", "Engelmann Spruce",
        "Black Hawthorn", "Subalpine Fir", "Ponderosa Pine", "Blue Spruce",
        "Blue Spruce", "Douglas Fir", "Paper Birch", "Mountain Mahogany",
        "Mountain Mahogany", "Paper Birch", "Red Alder", "Limber Pine",
        "Red Alder", "Blue Spruce", "Paper Birch", "Western White Pine",
        "Blue Spruce", "Western Larch", "Black Hawthorn", "Ponderosa Pine",
        "Limber Pine", "Western Larch", "Western Serviceberry", "Red Alder",
        "Western White Pine", "Grand Fir", "Engelmann Spruce", "Douglas Fir",
        "Engelmann Spruce", "Paper Birch", "Western Larch", "Limber Pine",
        "Ponderosa Pine", "Douglas Fir", "Paper Birch", "Limber Pine",
        "Subalpine Fir", "Mountain Hemlock", "Western White Pine", "Grand Fir",
        "Blue Spruce", "Black Cottonwood", "Paper Birch", "Water Birch",
        "Grand Fir", "Western Serviceberry", "Limber Pine", "Quaking Aspen",
        "Mountain Hemlock", "Ponderosa Pine", "Western White Pine", "Grand Fir",
        "Water Birch", "Grand Fir", "Mountain Mahogany", "Water Birch",
        "Western White Pine", "Blue Spruce", "Paper Birch", "Ponderosa Pine",
        "Lodgepole Pine", "Western Hemlock", "Blue Spruce", "Red Alder",
        "Quaking Aspen", "Quaking Aspen", "Mountain Hemlock", "Water Birch",
        "Engelmann Spruce", "Grand Fir", "Grand Fir", "Rocky Mountain Juniper",
        "Red Alder", "Whitebark Pine", "Engelmann Spruce", "Mountain Hemlock",
        "Western Larch", "Mountain Mahogany", "Whitebark Pine", "Paper Birch",
        "Rocky Mountain Juniper", "Red Alder", "Grand Fir", "Black Hawthorn",
        "Chokecherry", "Red Alder", "Blue Spruce", "Rocky Mountain Juniper",
        "Grand Fir", "Western Larch", "Western Larch", "Whitebark Pine",
        "Water Birch", "Limber Pine", "Black Cottonwood", "Engelmann Spruce",
        "Grand Fir", "Mountain Mahogany", "Mountain Hemlock", "Paper Birch",
        "Subalpine Fir", "Whitebark Pine", "Limber Pine", "Lodgepole Pine",
        "Ponderosa Pine", "Black Cottonwood", "Whitebark Pine", "Douglas Fir",
        "Paper Birch", "Blue Spruce", "Whitebark Pine", "Black Cottonwood",
        "Western Red Cedar", "Black Hawthorn", "Chokecherry", "Blue Spruce",
        "Whitebark Pine", "Western Hemlock", "Douglas Fir", "Subalpine Fir",
        "Red Alder", "Black Cottonwood", "Western Hemlock", "Engelmann Spruce"
    ]

    # Above is a list of trees that a forest ranger observed in Idaho.
    # Write Python code to count how many of each type of tree the
    # ranger observed. Hint: use a dictionary to store a count of each
    # type of tree.

    # Create an empty dictionary to hold the counts.
    tree_count_dict = { }

    # Write a loop to iterate through the list of trees.
    for tree_type in sampled_list:
        # print(tree_type)
        if tree_type in tree_count_dict:
            # This tree type is already in the dictionary, so retrieve the count,
            # increment the count, and store the new count in the dictiomnary in the dictionary again.
            count = tree_count_dict[tree_type]

            # Increment the count.
            count += 1

            #Store the new count back into the dictionary.
            tree_count_dict[tree_type] = count

            # Do all three steps in one line of code.
            # tree_count_dict[tree_type] += 1

        else:
            # This tree type is not yet in the dictionary, so we put
            # this tree itype in the dictionary with a count of 1.
            tree_count_dict[tree_type] = 1

    print(tree_count_dict)


if __name__ == "__main__":
    main()
