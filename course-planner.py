from collections import deque

def finish(numCourses, prerequisites):
    course_graph = [[] for _ in range(numCourses)]
    prerequisite_count = [0] * numCourses

    for course, prerequisite in prerequisites:
        course_graph[prerequisite].append(course)
        prerequisite_count[course] += 1

    available_courses = deque()

    for course in range(numCourses):
        if prerequisite_count[course] == 0:
            available_courses.append(course)

    completed_courses = 0

    while available_courses:
        current_course = available_courses.popleft()
        completed_courses += 1

        for next_course in course_graph[current_course]:
            prerequisite_count[next_course] -= 1

            if prerequisite_count[next_course] == 0:
                available_courses.append(next_course)

    return completed_courses == numCourses


print(finish(2, [[1, 0]]))

print(finish(2, [[1, 0], [0, 1]]))
