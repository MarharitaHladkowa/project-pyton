work_experiences = [0, 1, 3, 5, 8]
developer_types = []
def classify_developer(experience):
    if experience <= 1:
        developer_types.append("Junior ")
    elif experience > 1 and experience <= 5:
        developer_types.append("Mid-level ")
    else:
        developer_types.append("Senior ")
    return developer_types
 for exp in work_experiences:
    classify_developer(exp)
print(classify_developer(work_experiences))