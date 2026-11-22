import json
q = json.load(open('drafts/0002-quiz.json'))
k = json.load(open('drafts/0002-key.json'))
I = q['items']
K = k['items']
I[0]['stem'] = "A teammate writes the booking part of the makerspace assistant as a Python script with three lines: extract = ask_model(student_message); slots = check_calendar(extract); reply = ask_model(slots). Each request runs through it. How should the team classify this design?"
I[0]['options'] = [
    {"id": "a", "text": "An agent, because it calls a tool to get information from the booking system"},
    {"id": "b", "text": "An agent, because a language model is called more than once per request"},
    {"id": "c", "text": "A workflow, because the code, not the model, sets which step runs next"},
    {"id": "d", "text": "A workflow, because it is simple, and agents need many more than three steps"}]
K[0]['distractors'] = {"a": "M7", "b": "M7", "d": "M11"}
I[1]['stem'] = "Another design gives a model the goal \"book this student a slot\" and three tools: check_calendar, suggest_alternative_slot and book_slot. The program only runs whichever tool the model names, returns the result, and repeats until the model says it is done. Is this a workflow or an agent, and who owns the control flow?"
K[1]['answer'] = "An agent: the model owns the control flow, choosing each next step."
K[1]['accepted'] = ["agent, the model decides the next step", "agent; the model owns the control flow", "An agent, because the model chooses which tool to call next", "agent, the model steers"]
K[1]['rationale'] = "The model decides which tool runs next and when to stop, so the model owns the control flow and it is an agent. Calling it a workflow because a program runs the tools confuses who executes a step with who chooses it; the program only carries out the model's choices."
I[2]['stem'] = "You build a bot that posts a recap after every NBA game. For each finished game it fetches the box score, asks a model to write a three-sentence recap, and posts it to the team's channel. The budget is small. Which design is the better choice?"
I[2]['options'][3] = {"id": "d", "text": "An agent, because anything that calls a model to write text counts as an agent"}
K[2]['distractors'] = {"b": "M8", "c": "M8", "d": "M7"}
I[3]['stem'] = "A student asks the makerspace assistant: \"I want to build an enclosure with a 3D-printed base and a laser-cut lid. Which machines, trainings and open time slots do I need?\" Different projects need different machines and trainings. What is the best reason to let a model steer this request as an agent?"
I[3]['options'] = [
    {"id": "a", "text": "An agent is usually more accurate than a workflow, so it suits any complex request"},
    {"id": "b", "text": "An agent usually needs fewer model calls, which keeps the cost per request lower"},
    {"id": "c", "text": "An agent can call tools, which a workflow cannot do at all"},
    {"id": "d", "text": "Which lookup comes next depends on earlier results, so the model must choose each step"}]
I[4]['stem'] = "At the design review a teammate proposes making the booking confirmation step (check the calendar, write the booking, send the confirmation) an agent \"so it can handle anything.\" Name one cost of that choice compared with a fixed workflow."
K[4]['answer'] = "Higher cost per request (more model calls to choose steps that code could fix)."
K[4]['accepted'] = ["higher cost", "more model calls", "slower", "higher latency", "less predictable", "less reliable", "more cost and latency", "it costs more per request", "less predictable behaviour"]
K[4]['rationale'] = "An agent spends model calls choosing steps that are already known, which raises cost and latency and makes behaviour less predictable. Answers about flexibility name a benefit, not a cost (M8)."
I[5]['options'][3]['text'] = "Working out why a student's laser-cut part keeps coming out burnt, trying different settings and checking each result"
json.dump(q, open('quizzes/0002.json', 'w'), indent=2)
json.dump(k, open('keys/0002.json', 'w'), indent=2)
open('review-records/0002-quiz.md', 'w').write("""# Review record, quiz 0002 (O4)

Reviews run: 1 (a second was skipped; fixes were applied directly).

Findings and changes:
- Stems giving the answer away (q1-q4): removed "same order", "steps never change" and the lookup counts; q1 now shows the code; q2 now shows an agent design so q1 and q2 test opposite sides.
- Weak wrong options (q1 d, q3 d, q4 a): replaced with M11 and M7 options; softened q4 a; equalised q4 option lengths.
- Single-answer risk (q5): accepted list widened to cost, latency and unpredictability singly; q5 now uses a concrete part of the assistant.
- q6 option d reworded so it is not a fixed retry list. q6 touches mixing workflow and agent only lightly; left as is.
- Misconception ids new to the workspace (0001 used M1, M3, M4, M6): M7 = tool use or repeated model calls make an agent; M8 = agents are always more capable; M11 = agents are the ones with many steps. Option q4 b (agents are cheaper) is unmapped.
""")
