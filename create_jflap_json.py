
import xml.etree.ElementTree as ET
from dfa import (
    JSON_STATES,
    JSON_ALPHABET,
    JSON_ACCEPTING,
    JSON_TRANSITIONS,
    JSON_DEAD,
)

# Give every DFA state a JFLAP numeric ID.
states = sorted(JSON_STATES - {JSON_DEAD})
states.append(JSON_DEAD)
state_id = {state: i for i, state in enumerate(states)}

root = ET.Element("structure")
ET.SubElement(root, "type").text = "fa"
automaton = ET.SubElement(root, "automaton")

# Create states.
for state in states:
    sid = state_id[state]
    element = ET.SubElement(automaton, "state", {
        "id": str(sid),
        "name": f"q{sid}"
    })

    ET.SubElement(element, "x").text = str(100 + (sid % 8) * 100)
    ET.SubElement(element, "y").text = str(100 + (sid // 8) * 80)

    if state == "":
        ET.SubElement(element, "initial")

    if state in JSON_ACCEPTING:
        ET.SubElement(element, "final")

# Create transitions.
for state in states:
    for symbol in sorted(JSON_ALPHABET):
        destination = JSON_TRANSITIONS.get(
            (state, symbol),
            JSON_DEAD
        )

        transition = ET.SubElement(automaton, "transition")
        ET.SubElement(transition, "from").text = str(state_id[state])
        ET.SubElement(transition, "to").text = str(state_id[destination])
        ET.SubElement(transition, "read").text = symbol

tree = ET.ElementTree(root)
ET.indent(tree, space="  ")
tree.write("json_bouncer_json_dfa.jff", encoding="UTF-8", xml_declaration=True)

print("Created json_bouncer_json_dfa.jff")
print("States:", len(states))
print("Accepting states:", len(JSON_ACCEPTING))
