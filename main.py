work_experiences = [0, 1, 3, 5, 8]
developer_types = []
def classify_developer(experience):
    if experience <= 1:
        return "Junior"
    elif experience > 1 and experience <= 5:
        return "Mid-level"
    else:
        return "Senior"
for exp in work_experiences:
    print(classify_developer(exp))