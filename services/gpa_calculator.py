async def gpa_calculator(course_credits : list,grade_points : list):
    
    cred_sum = 0
    point_sum = 0
    for credits in course_credits :
        cred_sum = cred_sum + credits
    for gradePoints in grade_points :
        point_sum = point_sum + gradePoints
    gpa = point_sum/cred_sum
    return gpa

    





