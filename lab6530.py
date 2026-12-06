teams = {
    "BOSTON CELTICS": [3, 2, 0, 1, 8],
    "NEW YORK KNICKS": [10, 3, 3, 4, 19],
    "INDIANA PACERS": [4, 2, 2, 0, 11],
    "MIAMI HEAT": [12, 2, 5, 5, 9],
    "ATLANTA HAWKS": [5, 2, 2, 1, 10],
    "CHICAGO BULLS": [25, 10, 9, 6, 38]
}

for team, stats in teams.items():
    print(team, *stats)