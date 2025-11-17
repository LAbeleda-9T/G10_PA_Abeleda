# working with sets
from pyscript import display

# Create 2 sets of students in clubs
Varsity = {'yohan', 'leona', 'mark', 'jacob'}
SocialStudiesClub = {'clyde', 'jacob', 'zendaya'}

# Display the two clubs (with {})
display(f"Varsity Members: {Varsity}", target="output")
display(f"Social Studies Club Members: {SocialStudiesClub}", target="output")

# Set operations
all_students = Varsity | SocialStudiesClub # union
both_clubs = Varsity & SocialStudiesClub # intersection
only_club1 = Varsity - SocialStudiesClub # Varsity only
only_club2 = SocialStudiesClub - Varsity # Social Studies Club only
exactly_one = Varsity ^ SocialStudiesClub# symmetric difference

# Display all results exactly as they are (with {})
display(f"Students in at least one club: {all_students}", target="output")
display(f"Students in both clubs: {both_clubs}", target="output")
display(f"Students only in Varsity: {only_club1}", target="output")
display(f"Students only in Social Studies Club: {only_club2}", target="output")
display(f"Students in exactly one club: {exactly_one}", target="output")
