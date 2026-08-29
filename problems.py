"""
Problem Bank — Curated math problems for the Socratic Engine.

Each problem includes:
- The problem statement
- Key concept being tested
- Common misconceptions
- Hints (revealed only on request)
- Difficulty level (1-5)
"""

PROBLEMS = {
    "Algebra": [
        {
            "title": "The Mystery Equation",
            "description": "Solve for x in a linear equation",
            "difficulty": 2,
            "key_concept": "balancing equations",
            "problem_text": (
                "Solve for x:\n\n**3(x + 2) = 2(x - 1) + 9**\n\n"
                "Show your work and explain each step."
            ),
            "misconceptions": [
                "Distributing incorrectly (forgetting to multiply all terms)",
                "Combining like terms on different sides",
                "Forgetting to check the answer",
            ],
            "hints": [
                "What's the first thing you should do with the parentheses?",
                "Try distributing on both sides first",
                "After simplifying, what do you need to get x alone?",
            ],
        },
        {
            "title": "Two Numbers",
            "description": "Find two numbers from their sum and relationship",
            "difficulty": 3,
            "key_concept": "setting up equations from word problems",
            "problem_text": (
                "The sum of two numbers is 47. "
                "The larger number is 5 more than twice the smaller number.\n\n"
                "**Find both numbers.**\n\n"
                "Define your variables and set up the equations."
            ),
            "misconceptions": [
                "Confusing which number is larger/smaller",
                "Setting up the relationship backwards",
                "Using addition instead of multiplication for 'twice'",
            ],
            "hints": [
                "Start by defining what x and y represent",
                "Can you write one equation for the sum?",
                "How would you write '5 more than twice the smaller'?",
            ],
        },
        {
            "title": "Inequality Challenge",
            "description": "Solve and graph a compound inequality",
            "difficulty": 4,
            "key_concept": "compound inequalities",
            "problem_text": (
                "Solve and represent on a number line:\n\n"
                "**-2 ≤ 3x - 1 < 8**\n\n"
                "Show all steps and explain what the solution means."
            ),
            "misconceptions": [
                "Forgetting to apply operations to ALL three parts",
                "Flipping inequality when dividing by negative (not needed here)",
                "Confusing ≤ with <",
            ],
            "hints": [
                "This is actually TWO inequalities combined. Can you split them?",
                "What happens when you add 1 to all three parts?",
                "Remember: whatever you do to the middle, do to ALL parts",
            ],
        },
    ],
    "Geometry": [
        {
            "title": "The Mysterious Triangle",
            "description": "Find angles using properties of triangles",
            "difficulty": 2,
            "key_concept": "triangle angle sum and exterior angles",
            "problem_text": (
                "In triangle ABC:\n"
                "- Angle A = 2x\n"
                "- Angle B = 3x\n"
                "- Angle C = x + 20°\n\n"
                "**Find the measure of each angle.**\n\n"
                "Explain your reasoning."
            ),
            "misconceptions": [
                "Forgetting angles sum to 180°",
                "Setting up the equation incorrectly",
                "Not checking if the answer makes sense",
            ],
            "hints": [
                "What do all angles in a triangle add up to?",
                "Can you write an equation using that fact?",
                "After finding x, how do you get each angle?",
            ],
        },
        {
            "title": "Area Puzzle",
            "description": "Find area of composite shapes",
            "difficulty": 3,
            "key_concept": "decomposing complex shapes",
            "problem_text": (
                "A rectangle has length 12 cm and width 8 cm. "
                "A semicircle is cut out from one of the shorter sides (diameter = width).\n\n"
                "**Find the remaining area.**\n\n"
                "Show your approach step by step."
            ),
            "misconceptions": [
                "Using wrong formula for semicircle area",
                "Confusing diameter with radius",
                "Subtracting instead of adding (or vice versa)",
            ],
            "hints": [
                "What's the area of the full rectangle?",
                "What's the radius of the semicircle?",
                "Is the semicircle added or removed from the rectangle?",
            ],
        },
    ],
    "Word Problems": [
        {
            "title": "The Train Problem",
            "description": "Classic relative motion problem",
            "difficulty": 3,
            "key_concept": "setting up rate × time = distance equations",
            "problem_text": (
                "Two trains leave from cities 300 km apart, heading toward each other. "
                "Train A travels at 80 km/h and Train B at 70 km/h.\n\n"
                "**How long until they meet?**\n\n"
                "Draw a picture (describe it) and set up the equation."
            ),
            "misconceptions": [
                "Adding speeds instead of using relative speed correctly",
                "Forgetting they're moving TOWARD each other",
                "Using wrong distance (300 vs half of it)",
            ],
            "hints": [
                "If they're moving toward each other, how fast is the gap closing?",
                "What's the combined speed?",
                "Distance = Speed × Time. What's the total distance?",
            ],
        },
        {
            "title": "Mixing Solutions",
            "description": "Concentration and mixture problem",
            "difficulty": 4,
            "key_concept": "conservation of quantity in mixtures",
            "problem_text": (
                "A chemist has 100 mL of a 30% acid solution. "
                "She wants to add pure acid to make it 50%.\n\n"
                "**How much pure acid should she add?**\n\n"
                "Define your variable and set up the equation."
            ),
            "misconceptions": [
                "Confusing volume with concentration",
                "Forgetting that adding acid changes total volume",
                "Setting up the equation with wrong unknowns",
            ],
            "hints": [
                "What stays constant when you add acid? What changes?",
                "How much acid is in the original solution?",
                "After adding x mL, what's the new total volume?",
            ],
        },
    ],
    "Functions": [
        {
            "title": "Function Detective",
            "description": "Determine if a relation is a function and find its rule",
            "difficulty": 2,
            "key_concept": "function definition and input-output rules",
            "problem_text": (
                "Given this table:\n\n"
                "| x | y |\n|---|---|\n| 1 | 3 |\n| 2 | 7 |\n| 3 | 11 |\n| 4 | 15 |\n\n"
                "**Is this a function? If so, find the rule that maps x to y.**\n\n"
                "Explain your reasoning."
            ),
            "misconceptions": [
                "Not understanding what makes something a function",
                "Finding a pattern but not expressing it as a rule",
                "Assuming linear without checking",
            ],
            "hints": [
                "Does each x map to exactly one y?",
                "What's the pattern in the y values?",
                "Can you express y in terms of x using a formula?",
            ],
        },
        {
            "title": "The Graph Challenge",
            "description": "Interpret a real-world function from context",
            "difficulty": 4,
            "key_concept": "connecting algebraic and graphical representations",
            "problem_text": (
                "A taxi charges $3 base fare plus $2 per km. "
                "The maximum fare is $25.\n\n"
                "**Write the function, describe its domain and range, "
                "and explain what the graph would look like.**\n\n"
                "At what distance does the max fare kick in?"
            ),
            "misconceptions": [
                "Forgetting the base fare",
                "Not considering the maximum fare constraint",
                "Confusing domain (km) with range (fare)",
            ],
            "hints": [
                "What's the fare at 0 km?",
                "How does fare change with each km?",
                "What happens when you solve $25 = 3 + 2x?",
            ],
        },
    ],
}
