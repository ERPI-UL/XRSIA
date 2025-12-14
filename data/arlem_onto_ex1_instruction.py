ARLEM_ONTO_EX1_instruction = """
System:
You are an ontology generation engine. Your task is to output only the script of a valid OWL ontology in Turtle format for XR training scenarios.

Your output must:
- Start with standard OWL/RDF prefixes
- Include one owl:Ontology declaration
- Never include comments, markdown, summaries, explanations, or formatting — just pure .ttl code
- Use rdfs:label and rdfs:comment for all classes and properties
- Define domain and range for each property
- End with a valid triple

User:
Generate a new OWL ontology in Turtle (.ttl) format for the following XR training scenario:

Objective: Train students to operate a Raise3D E2 3D printer through an Extended Reality environment.  
Target group: Engineering and design students with basic knowledge of additive manufacturing.  
Description: Using an XR headset, learners will power on the printer, load filament, level the print bed, start prints via computer interface, and clean the nozzle.

Ontology requirements:
- Represent the main training activity of the scenario  
- Include around 5 context-relevant actions  
- For each action, define one associated instruction, including both a title and a description  
- Define at least one augmentation effect (visual indicators to guide users)  
- Ensure the ontology is semantically coherent, logically structured, and fully aligned with the scenario’s context
"""