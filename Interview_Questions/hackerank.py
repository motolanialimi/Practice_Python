def findMaxTeamSize(skills):
    # Calculate the frequency of each skill level
    skill_counts = {}
    for skill in skills:
        if skill in skill_counts:
            skill_counts[skill] += 1
        else:
            skill_counts[skill] = 1
    
    # Sort the skill levels to easily find consecutive levels
    sorted_skills = sorted(skill_counts.keys())
    
    # Initialize variables to track the maximum team size
    max_team_size = 0
    current_team_size = 0
    prev_skill = None
    
    # Traverse sorted skill levels to find the largest consecutive group
    for skill in sorted_skills:
        if prev_skill is not None and skill == prev_skill + 1:
            current_team_size += skill_counts[skill]
        else:
            current_team_size = skill_counts[skill]
        
        # Update the maximum team size found so far
        max_team_size = max(max_team_size, current_team_size)
        
        # Update previous skill tracker
        prev_skill = skill
    
    return max_team_size

if __name__ == '__main__':
    # Read the input skills from standard input
    skills = list(map(int, input().strip().split()))
    
    # Compute the maximum team size
    result = findMaxTeamSize(skills)
    
    # Output the result to standard output
    print(result)
