Rustom_Hewad-CA06.py
#This program generates alien names for actors and displays the film credits with a director's name.

def get_actor_lists():
    # Returns the lists of actor given names and family names
    given_names = ['andrei', 'harry', 'yuan', 'sadiq', 'zeng']
    family_names = ['stephens', 'venables', 'spield', 'elbahi', 'ergan']
    return given_names, family_names

def generate_alien_names(given_names, family_names):
    # Creates alien names by combining parts of given and family names
    alien_names = []
    for i in range(5):
        first_two_given = given_names[i][:2]  # First 2 letters of the given name
        first_three_family = family_names[i][:3]  # First 3 letters of the family name
        alien_name = first_three_family + first_two_given
        alien_names.append(alien_name)
    return alien_names

def get_director_name(family_names):
    # Creates the director's name by taking the first 2 characters of each family name
    director_name = ''.join([name[:2] for name in family_names]).capitalize()
    return director_name

def display_credits(given_names, family_names, alien_names):
    # Displays the film credits with actor names and their alien characters
    film_name = "Alien Adventures: Return of the Unknown"
    director_name = get_director_name(family_names)

    print(f"{director_name} presents")
    print(f"Name of Film: {film_name}")
    print("\nThe cast:\n")
    for i in range(5):
        actor_name = given_names[i].capitalize() + " " + family_names[i].capitalize()
        print(f"{actor_name} played the part of {alien_names[i].capitalize()}")

def main():
    # Main function to run the program
    given_names, family_names = get_actor_lists()
    alien_names = generate_alien_names(given_names, family_names)
    display_credits(given_names, family_names, alien_names)

# Run the program
main()
