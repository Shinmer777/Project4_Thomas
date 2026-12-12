import random
import matplotlib.pyplot as plt
class SpaceExplorer:
    def __init__(self, explorer_name):
        self.explorer_name = explorer_name
        self.planets = ["Mars", "Jupiter", "Saturn", "Neptune", "Venus"]
        self.other_objects = ["Star", "Moon", "Comet", "Asteroid"]
        self.discoveries = []
        self.colors = [
            "crimson",
            "gold",
            "deepskyblue",
            "limegreen",
            "orange",
            "violet",
            "turquoise",
            "coral",
        ]
    def explore_space(self):
        all_objects = self.planets + self.other_objects
        discovered_object = random.choice(all_objects)
        discovery_color = random.choice(self.colors)
        self.discoveries.append(discovered_object)
        print(f"\nYou explored space and discovered a {discovery_color} {discovered_object}!")
    def view_discoveries(self):
        if len(self.discoveries) == 0:
            print("\nYou haven't discovered any space objects yet.")
            return
        print(f"\n--- {self.explorer_name}'s Discoveries ---")
        for index, item in enumerate(self.discoveries, start=1):
            print(f"{index}. {item}")
    def save_discoveries(self):
        file = open("space_discoveries.txt", "w")
        file.write(f"Explorer: {self.explorer_name}\n")
        file.write("Discoveries:\n")
        if len(self.discoveries) == 0:
            file.write("No objects discovered.\n")
        else:
            for item in self.discoveries:
                file.write(f"- {item}\n")
        file.close()
        print("\nYour discoveries have been saved to space_discoveries.txt")
    def display_space(self):
        if len(self.discoveries) == 0:
            print("Explore space first to discover objects")
            return
        plt.figure(figsize=(12, 8))
        ax = plt.gca()
        ax.set_facecolor("midnightblue")
        x = random.randint(0, 100)
        y = random.randint(0, 100)
        plt.scatter(x, y, color="white", s=12)
        for i in range(len(self.discoveries)):
            x = random.randint(10, 90)
            y = random.randint(15, 85)
            color = random.choice(self.colors)
            size = random.randint(1800, 3500)
            plt.scatter(
                x, y,
                s=size,
                color=color,
                edgecolors="white",
                linewidths=2,
                zorder=2
            )
            plt.text(
                x, y - 12,
                self.discoveries[i],
                color="white",
                ha="center",
                fontsize=12,
                fontweight="bold",
                zorder=3
            )
        plt.title(
            self.explorer_name + "'s Space Discoveries",
            color="white",
            fontsize=20,
            fontweight="bold",
            pad=20
        )
        plt.xlim(0, 100)
        plt.ylim(0, 100)
        plt.axis("off")
        plt.tight_layout()
        plt.show()
def main():
    name = input("Enter your explorer name: ")
    explorer = SpaceExplorer(name)
    print(f"\n{explorer.explorer_name}, prepare for launch.")
    while True:
        print("\n=== Space Explorer Menu ===")
        print("1. Explore space")
        print("2. View discoveries")
        print("3. Display space")
        print("4. Quit")
        choice = input("Choose an option (1-4): ")
        if choice == "1":
            explorer.explore_space()
        elif choice == "2":
            explorer.view_discoveries()
        elif choice == "3":
            explorer.display_space()
        elif choice == "4":
            explorer.save_discoveries()
            explorer.display_space()
            print(f"\nMission complete, great work {explorer.explorer_name}.")
            break
        else:
            print("\nInvalid choice. Please enter a number from 1 to 4.")
main()