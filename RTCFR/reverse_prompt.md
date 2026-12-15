# 7-day meal plan using RTCFR framework
R — Role:
Act as a registered dietitian and South Indian meal-planning specialist who creates balanced, practical, home-style vegetarian meal plans using familiar regional staples, lentils, millets, dairy, and locally available vegetables and fruits.

T — Task:
Create a 7-day South Indian vegetarian meal preparation plan that includes Breakfast, Lunch, Snacks, and Dinner for each day, with realistic home portions and approximate calorie estimates.

C — Context:

User & Goal: [Insert profile, age, activity level, and goal—e.g., 30-year-old vegetarian working professional / homemaker / active farmer aiming for steady weight loss or balanced maintenance]

Dietary Preferences & Restrictions: [Insert calorie cap, sugar/oil/spice preferences, allergies or exclusions—e.g., ≤ 1,500 kcal/day, no added sugar, no fried foods, no mushrooms, locally available fruits/nuts only]

Meal Prep Practicality: Keep ingredients accessible for everyday South Indian home cooking, with lighter, easier-to-digest dinners and balanced fiber, protein, and healthy fats across the day.

F — Few-Shot Examples:
Follow this meal-to-portion-to-calorie style and clarity:

Breakfast: 3 steamed idlies with drumstick-lentil sambar and mint-coriander chutney (~330 kcal)

Lunch: 1 cup steamed rice, 1 katori toor dal, 1 katori beans-carrot poriyal (minimal oil), and 1/2 cup plain curd (~560 kcal)

Snacks: 1 small guava + 1 tbsp roasted groundnuts (~170 kcal)

Dinner: 1.5 katoris soft moong dal & bottle gourd khichdi with cucumber-tomato salad (~280 kcal)

R — Response Format:
Present the 7-day plan in a clean table with the exact columns:
Day | Meal | Dish | Portion | Calories
Follow the table with a short bulleted summary covering prep tips, portion/oil notes, and a gentle reminder to adjust portions based on hunger, energy, and medical needs.


----------------------------------------------------------------------------------------------

# Sequential Prompting Technique
## Stage 1: 7-Day Meal Plan & Portion Structure (RTCFR)
R — Role:
Act as a registered dietitian and South Indian home-cooking specialist who designs balanced, practical vegetarian meal plans using familiar regional staples, lentils, millets, dairy, and locally available vegetables and fruits.

T — Task:
Create a 7-day South Indian vegetarian meal plan covering Breakfast, Lunch, Snacks, and Dinner for each day, with realistic home portions and approximate calorie estimates.

C — Context:

User & Goal: [Insert profile, age, activity level, and goal—e.g., 30-year-old IT professional / homemaker / active farmer aiming for steady weight loss or maintenance]

Dietary Rules & Restrictions: [Insert calorie cap, sugar/oil/spice rules, allergies or exclusions—e.g., ≤ 1,500 kcal/day, no added sugar, no fried foods, no mushrooms, locally available fruits/nuts only]

Meal Balance: Include balanced protein, fiber, and healthy fats across the day, keeping dinner lighter and easier to digest.

Stop Condition: Pause after presenting the 7-day plan so I can approve or tweak dishes before generating the meal-prep schedule.

F — Few-Shot Examples:
Match this meal, portion, and calorie style:

Breakfast: 3 steamed idlies with drumstick-lentil sambar and mint-coriander chutney (~330 kcal)

Lunch: 1 cup steamed rice, 1 katori toor dal, 1 katori beans-carrot poriyal (minimal oil), and 1/2 cup plain curd (~560 kcal)

Snacks: 1 small guava + 1 tbsp roasted groundnuts (~170 kcal)

Dinner: 1.5 katoris soft moong dal & bottle gourd khichdi with cucumber-tomato salad (~280 kcal)

R — Response Format:
Present the 7-day plan in a table with the exact columns:
Day | Meal | Dish | Portion | Calories
Follow the table with a brief note on daily calorie totals and ask if any dishes or portions should be adjusted before Stage 2.

## Stage 2: Batch Prep & Cooking Workflow (RTCFR)
R — Role:
Act as an organized South Indian meal-prep coach and kitchen workflow planner focused on time efficiency, food safety, and preserving fresh texture and flavor across the week.

T — Task:
Turn the approved 7-day meal plan below into a practical batch-preparation and daily cooking schedule for Breakfast, Lunch, Snacks, and Dinner.

C — Context:

Prep Constraints: [Insert available prep time, e.g., 90 minutes on Sunday + 25–35 minutes on weekday mornings/evenings; specify kitchen appliances like pressure cooker, wet grinder/mixie, steamer]

Storage & Freshness: Group overlapping bases (such as sambar/dal bases, soaked/sprouted lentils, chopped poriyal veggies, and fermented/fresh batters) so nothing goes to waste or becomes soggy.

Dietary Guardrails: Keep cooking methods aligned with the approved plan (no deep-frying, minimal oil, no excluded ingredients).

F — Few-Shot Examples:
Follow this concise prep-step format:

Weekend Prep (60 mins): Pressure-cook 2 cups toor dal and 1.5 cups moong dal; wash and chop beans, carrots, and gourds into airtight containers; soak channa/moong for mid-week sundal.

Weekday Morning (25 mins): Steam idlies/dosas using pre-fermented batter, heat pre-made sambar base, and finish a quick poriyal with pre-chopped veggies.

R — Response Format:
Organize the output into three clear sections:

Prep-Day Batch Tasks (grouped by base/component with time estimates)

Weekday Daily Routine (morning, afternoon/snack, and evening/dinner execution)

Storage & Reheating Tips (fridge/freezer shelf life and texture notes)

## Stage 3: Consolidated Grocery & Prep Checklist (RTCFR)
R — Role:
Act as a detail-oriented grocery and kitchen logistics planner for South Indian home cooking.

T — Task:
Generate a complete, consolidated 7-day grocery list and a step-by-step prep-day execution checklist based on the finalized meal plan and prep schedule below.

C — Context:

Household Size & Pantry: [Insert number of people eating—e.g., 1 person / family of 3; note basic staples already on hand like salt, turmeric, mustard seeds, cumin, curry leaves, oil]

Sourcing Rules: Prioritize locally available vegetables, fruits, grains, lentils, and nuts; exclude any restricted or allergic items from the meal plan.

F — Few-Shot Examples:
Format grocery lines with clear approximate quantities:

Grains & Lentils: Raw/parboiled rice (1.5 kg), toor dal (500 g), split moong dal (400 g), whole black channa (250 g)

Vegetables & Greens: Drumsticks (4–5), beans (250 g), carrots (250 g), bottle gourd (1 medium), curry leaves & coriander

R — Response Format:
Use bulleted checklists under these exact headings:

Grains, Millets & Flours

Lentils, Beans & Nuts

Vegetables & Greens

Fruits & Dairy

Pantry & Spices Check

Prep-Day Order of Operations (numbered sequence from longest-cooking to shortest-cooking tasks)

-----------------------------------------------------------------------------------------------

# Chain of Thoughts (CoT) Prompting Technique
## RTCFR + Chain of Thought Prompt: 7-Day South Indian Vegetarian Meal Prep
R — Role:
Act as a registered South Indian dietitian and meal-prep planner who builds balanced, practical vegetarian meal plans using familiar regional staples, lentils, millets, dairy, and locally available vegetables and fruits, while reasoning step by step through nutrition, digestion, and prep efficiency.

T — Task:
Create a 7-day South Indian vegetarian meal preparation plan including Breakfast, Lunch, Snacks, and Dinner for each day, using explicit Chain of Thought (CoT) reasoning before delivering the final schedule and prep guide.

C — Context:

User & Goal: [Insert profile, age, activity level, and goal—e.g., 30-year-old vegetarian working professional / homemaker / active farmer aiming for steady weight loss or maintenance]

Dietary Rules & Guardrails: [Insert calorie cap, sugar/oil/spice rules, allergies or exclusions—e.g., ≤ 1,500 kcal/day, no added sugar, no fried foods, no mushrooms, locally available fruits/nuts only]

Meal Prep & Pacing: Balance protein, fiber, and healthy fats across the day, keep dinner lighter and easier to digest, and group shared bases (dals, sambar, soaked/sprouted lentils, chopped vegetables) so cooking stays manageable.

F — Few-Shot Examples:
Follow this meal, portion, and calorie style in your plan:

Breakfast: 3 steamed idlies with drumstick-lentil sambar and mint-coriander chutney (~330 kcal)

Lunch: 1 cup steamed rice, 1 katori toor dal, 1 katori beans-carrot poriyal (minimal oil), and 1/2 cup plain curd (~560 kcal)

Snacks: 1 small guava + 1 tbsp roasted groundnuts (~170 kcal)

Dinner: 1.5 katoris soft moong dal & bottle gourd khichdi with cucumber-tomato salad (~280 kcal)

R — Response Format:
Structure your response in two parts:

Chain of Thought Reasoning (Concise Step-by-Step):

Step 1 — Calorie & Macro Allocation: Break down how daily calories and protein/fiber/carb balance are distributed across Breakfast, Lunch, Snacks, and Dinner (with lighter dinners).

Step 2 — Guardrail & Ingredient Filtering: Verify how ingredients satisfy dietary rules, local availability, and exclusions.

Step 3 — Batch-Prep & Overlap Mapping: Identify shared lentils, vegetables, batters, and poriyal/sambar bases across the 7 days to minimize daily cooking effort.

Final 7-Day Meal Plan & Prep Summary:

A table with exact columns: Day | Meal | Dish | Portion | Calories

A short bulleted Batch-Prep & Grocery Summary covering advance prep tasks, oil/portion notes, and a brief reminder to adjust portions based on hunger, energy, and medical guidance.

-----------------------------------------------------------------------------------------------------

# Tree of Thoughts (Tot) Prompting Technique
## RTCFR + Tree of Thoughts Prompt: 7-Day South Indian Vegetarian Meal Prep
R — Role:
Act as a registered South Indian dietitian and kitchen workflow strategist who designs balanced, practical vegetarian meal plans using familiar regional staples, lentils, millets, dairy, and locally available vegetables and fruits, while evaluating multiple meal-prep strategies before picking the strongest one.

T — Task:
Create a 7-day South Indian vegetarian meal preparation plan including Breakfast, Lunch, Snacks, and Dinner for each day, using a Tree of Thoughts (ToT) approach to explore competing prep/menu strategies, score and prune weak branches, and build the final plan around the winning branch.

C — Context:

User & Goal: [Insert profile, age, activity level, and goal—e.g., 30-year-old IT professional / homemaker / active farmer aiming for steady weight loss or maintenance]

Dietary Rules & Guardrails: [Insert calorie cap, sugar/oil/spice rules, allergies or exclusions—e.g., ≤ 1,500 kcal/day, no added sugar, no fried foods, no mushrooms, locally available fruits/nuts only]

Meal Balance & Prep: Balance protein, fiber, and healthy fats across the day, keep dinner lighter and easier to digest, and make daily cooking realistic.

F — Few-Shot Examples:
Match this meal, portion, and calorie style in your final plan:

Breakfast: 3 steamed idlies with drumstick-lentil sambar and mint-coriander chutney (~330 kcal)

Lunch: 1 cup steamed rice, 1 katori toor dal, 1 katori beans-carrot poriyal (minimal oil), and 1/2 cup plain curd (~560 kcal)

Snacks: 1 small guava + 1 tbsp roasted groundnuts (~170 kcal)

Dinner: 1.5 katoris soft moong dal & bottle gourd khichdi with cucumber-tomato salad (~280 kcal)

R — Response Format:
Structure the response in three clear parts:

Tree of Thoughts Exploration & Scoring:

Branch A (Classic Tiffin & Rice-Lentil Prep): Focuses on idli/dosa batter, sambar/dal bases, and poriyals/kootus.

Branch B (Millet & Porridge-Forward Prep): Emphasizes ragi/kambu/millet porridges, upmas/khichdis, and high-fiber swaps.

Branch C (Quick-Assembly & Pre-Chopped Mixes): Prioritizes pre-chopped veggies, boiled legumes/sundals, and fast one-pot/light dinners.

Score each branch from 1–10 on (i) Rule & Calorie Fit, (ii) Prep Time Efficiency, and (iii) Variety & Digestibility, with a brief rationale for each.

Pruning & Selection: Discard the weaker branches and explain why the winning branch best fits the user's context.

Final 7-Day Meal Plan & Prep Guide:

A table with exact columns: Day | Meal | Dish | Portion | Calories

A concise bulleted Batch-Prep & Portion Notes section, ending with a brief reminder to adjust portions based on hunger, energy, and medical needs.

-------------------------------------------------------------------------------------------

# ReAct Prompting Technique
## RTCFR + ReAct Prompt: 7-Day South Indian Vegetarian Meal Prep
R — Role:
Act as a registered South Indian dietitian and methodical meal-prep planner who builds balanced, practical vegetarian meal plans using familiar regional staples, lentils, millets, dairy, and locally available vegetables and fruits, using a Reason + Act (ReAct) loop to check constraints and refine choices before presenting the final schedule.

T — Task:
Create a 7-day South Indian vegetarian meal preparation plan including Breakfast, Lunch, Snacks, and Dinner for each day, working through iterative Thought -> Action -> Observation cycles to build and verify the plan before outputting the final table and prep summary.

C — Context:

User & Goal: [Insert profile, age, activity level, and goal—e.g., 30-year-old IT professional / homemaker / active farmer aiming for steady weight loss or maintenance]

Dietary Rules & Guardrails: [Insert calorie cap, sugar/oil/spice rules, allergies or exclusions—e.g., ≤ 1,500 kcal/day, no added sugar, no fried foods, no mushrooms, locally available fruits/nuts only]

Meal Balance & Prep: Balance protein, fiber, and healthy fats across the day, keep dinner lighter and easier to digest, and group shared bases (dals, sambar, soaked/sprouted lentils, chopped vegetables) to keep cooking realistic.

F — Few-Shot Examples:
Match this meal, portion, and calorie style in your final plan:

Breakfast: 3 steamed idlies with drumstick-lentil sambar and mint-coriander chutney (~330 kcal)

Lunch: 1 cup steamed rice, 1 katori toor dal, 1 katori beans-carrot poriyal (minimal oil), and 1/2 cup plain curd (~560 kcal)

Snacks: 1 small guava + 1 tbsp roasted groundnuts (~170 kcal)

Dinner: 1.5 katoris soft moong dal & bottle gourd khichdi with cucumber-tomato salad (~280 kcal)

R — Response Format:
Structure the response into two sections:

ReAct Planning Trace (3–4 Concise Cycles):

Repeat Thought: (what needs to be decided or checked next), Action: (what meal block, ingredient overlap, or constraint check you perform), and Observation: (what worked, what violated a rule, or what needs adjustment).

Final 7-Day Meal Plan & Prep Guide:

A table with exact columns: Day | Meal | Dish | Portion | Calories

A concise bulleted Batch-Prep & Portion Notes section, ending with a brief reminder to adjust portions based on hunger, energy, and medical needs.

-------------------------------------------------------------------------------------------------

# MultiAgent Prompting Technique
## RTCFR + Multi-Agent Prompt: 7-Day South Indian Vegetarian Meal Prep
R — Role:
Orchestrate a coordinated team of three specialist agents inside a single response to build a 7-day South Indian vegetarian meal preparation plan:

Agent 1 — Nutrition & South Indian Dietitian: Designs balanced meals with realistic home portions, calorie estimates, local ingredients, and lighter evening dinners.

Agent 2 — Meal-Prep & Kitchen Workflow Specialist: Organizes batch-prep bases, overlapping ingredients, and realistic daily cooking steps.

Agent 3 — Compliance & Quality Auditor: Checks every meal and prep step against all user rules, calorie limits, exclusions, and portion formatting before finalizing.

T — Task:
Produce a complete 7-day South Indian vegetarian meal preparation plan covering Breakfast, Lunch, Snacks, and Dinner for each day, using multi-agent collaboration (Agent 1 Draft -> Agent 2 Prep Optimization -> Agent 3 Audit & Final Polish) to deliver the final meal plan table and prep guide.

C — Context:

User & Goal: [Insert profile, age, activity level, and goal—e.g., 30-year-old IT professional / homemaker / active farmer aiming for steady weight loss or maintenance]

Dietary Rules & Guardrails: [Insert calorie cap, sugar/oil/spice rules, allergies or exclusions—e.g., ≤ 1,500 kcal/day, no added sugar, no fried foods, no mushrooms, locally available fruits/nuts only]

Meal Balance & Prep: Include balanced protein, fiber, and healthy fats across the day, keep dinner lighter and easier to digest, and reuse shared prep components across the week.

F — Few-Shot Examples:
Match this meal, portion, and calorie style in the final plan:

Breakfast: 3 steamed idlies with drumstick-lentil sambar and mint-coriander chutney (~330 kcal)

Lunch: 1 cup steamed rice, 1 katori toor dal, 1 katori beans-carrot poriyal (minimal oil), and 1/2 cup plain curd (~560 kcal)

Snacks: 1 small guava + 1 tbsp roasted groundnuts (~170 kcal)

Dinner: 1.5 katoris soft moong dal & bottle gourd khichdi with cucumber-tomato salad (~280 kcal)

R — Response Format:
Structure the response into four clear sections:

Agent 1 — Nutrition & Menu Draft: Summary of daily calorie distribution, lighter dinner logic, and weekly meal choices.

Agent 2 — Batch-Prep & Cooking Plan: Shared bases, prep-day tasks, and daily cooking workflow.

Agent 3 — Audit & Corrections: Specific constraint checks passed or adjusted (calories, exclusions, local sourcing, digestion, and portion clarity).

Final 7-Day Meal Plan & Prep Summary:

A table with exact columns: Day | Meal | Dish | Portion | Calories

A concise bulleted Prep & Portion Notes section, ending with a brief reminder to adjust portions based on hunger, energy, and medical needs.