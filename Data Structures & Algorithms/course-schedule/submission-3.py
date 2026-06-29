class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        course_dep_map = collections.defaultdict(list)
        visited = set()
        def dfs(course):
            if course in visited:
                return False
            if course_dep_map[course] == []:
                return True
            visited.add(course)
            for dependent_courses in course_dep_map[course]:
                if not dfs(dependent_courses):
                    return False
            visited.remove(course)
            course_dep_map[course] = []
            return True
        for course, dependent_course in prerequisites:
            course_dep_map[course].append(dependent_course)
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        return True
