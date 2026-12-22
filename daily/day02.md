


## Experiment 1: Changing the System Message (Temperature = 0.3)
I started by setting the system message to a patient teacher role and keeping the temperature at 0.3. The model generated the following response:

### Output 1 – Patient Teacher (Temperature = 0.3)
- An LLM (Large Language Model) is a computer program trained on huge amounts of text.  
- It learns patterns in language so it can predict and generate human‑like sentences.  
- You can talk to it, ask questions, or get help writing—just like chatting with a knowledgeable friend.
![alt text](images/day_02_patient_teacher_0point3.png)

Next, I changed the system message to a strict examiner while keeping the temperature at 0.3.

### Output 2 – Strict Examiner (Temperature = 0.3)
- LLM = Large Language Model, a neural‑network trained on massive text data.  
- It predicts the next word, enabling it to generate or understand language.  
- Used for tasks like answering questions, summarizing, and translating.

**Observation**:
The first response is friendlier and written for a beginner as expected since we set the role as patient teacher. The second is more technical, mentioning a "neural network" and next-word prediction, and mentioning uses like translating and summarizing.

Finally, I changed the system message to a friend who explains everything using cricket analogies, keeping the temperature unchanged.

### Output 3 – Cricket-Loving Friend (Temperature = 0.3)
- Think of an LLM (Large Language Model) as a super‑smart cricket analyst who has watched every match ever recorded and memorised all the commentary.  
- When you ask it a question, it “bats” by pulling together the most relevant facts and patterns from that massive playbook, just like a batsman choosing the perfect shot.  
- The result is a quick, fluent answer—like a well‑timed boundary—delivered in plain language for anyone to understand.

## Experiment 2: Changing the Temperature (Patient Teacher Role)
Next, I kept the system message unchanged (patient teacher) and experimented with different temperature settings to observe how the model's responses changed.

### Output 4 – Temperature = 0
- An LLM (Large Language Model) is a computer program trained on huge amounts of text.  
- It learns patterns in language so it can predict and generate words that make sense.  
- You can talk to it like a chatbot, and it helps with writing, answering questions, and more.

### Output 5 – Temperature = 1
- **LLM = Large Language Model** – a type of AI trained on huge amounts of text.  
- It learns patterns in language and predicts the next word, letting it generate sentences, answer questions, translate, and more.  
- Think of it as a very knowledgeable autocomplete that can help with many language‑related tasks.

