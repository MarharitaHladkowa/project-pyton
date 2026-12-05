work_experiences = [0, 1, 3, 5, 8]
developer_types = []
def classify_developer(experience):
    for exp in work_experiences:
        if exp <= 1:
            developer_types.append("Junior ")
        elif exp >1 and exp <= 5:
            developer_types.append("Mid-level ")
        else:
            developer_types.append("Senior ")
    return developer_types

print(classify_developer(work_experiences))