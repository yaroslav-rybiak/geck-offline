"""Use synthetic documents and never load the user's library."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class OfflineTest(unittest.TestCase):
    def test_library_and_rewrite(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory) / 'Example'
            folder.mkdir()
            (folder/'Radio.md').write_text('Headersecret\n---\nBeacon signal.')
            (folder/'Battery.md').write_text('Power reserve.')
            (folder/'Drinking_water.md').write_text(
                'English Wikipedia · Water\n---\nIn emergency situations, treatment '
                'can involve filtration.\n\n## References\n\nBibliographysecret')
            (folder/'Flood.md').write_text('Clean water in a city disaster scenario.')
            (folder/'Earthquake.md').write_text('Aftershocks.')
            (folder/'Bone_fracture.md').write_text('Fracture classification.')
            (folder/'Power_outage.md').write_text('Electrical supply interruption.')
            subprocess.run([sys.executable, '-B', '-c', """
from muse_bridge import rewrite, search, cited_json, cited_stream, source_footer
import json
sources = []
assert rewrite({'messages':[{'role':'user','content':'wiki: Beacon?'}]}, sources)
assert sources == ['Radio.md']
footer = source_footer(sources)
assert 'Radio.md' in footer and '/Example/Radio.md' in footer and 'file://' not in footer
reply = json.dumps({'choices':[{'message':{'content':'Answer'}}]}).encode()
assert json.loads(cited_json(reply, footer))['choices'][0]['message']['content'] == 'Answer' + footer
def event(delta, reason=None):
    return b'data: ' + json.dumps({'choices':[{'delta':delta,'finish_reason':reason}]}).encode()
start = event({'content':'Answer'})
stop_event = event({}, 'stop')
done = b'data: [DONE]'
for ending in [[stop_event, done], [done]]:
    output = list(cited_stream([start] + ending, footer))
    assert output[0] == start and output[2:] == ending
    assert json.loads(output[1][5:])['choices'][0]['delta']['content'] == footer
assert list(cited_stream([stop_event, done], footer)) == [stop_event, done]
split = [event({'content':'[Radio.md] [Miss'}),event({'content':'ing.md] [Another_Note]'})]
warning = list(cited_stream(split + [stop_event,done],footer))[2]
assert b'Unverified citations' in warning and b'Missing.md' in warning and b'Another_Note' in warning
assert b'Unverified citations' in cited_json(reply.replace(b'Answer', b'[Missing.md]'), footer)
assert b'Unverified citations' not in cited_json(reply.replace(b'Answer', b'[Radio.md]'), footer)
scenario = "There's been an earthquake, the power is out, my leg is broken and I'm running low on drinking water. What can I do?"
context = search(scenario, automatic=True)
assert len(context) <= 6100
incident = {'messages':[{'role':'user','content':scenario}]}
assert rewrite(incident)
instructions = incident['messages'][0]['content']
assert 'Ask others to bring safe water' in instructions
assert 'Call from a safe distance' in instructions
assert 'omit generic instructions to drop' in instructions
assert 'never with the chat' in instructions
assert 'avoid moving or raising' in instructions
for name in ['Earthquake', 'Power_outage', 'Bone_fracture', 'Drinking_water']:
    assert f'[{name}.md]' in context, context
assert not search('Headersecret')
assert not search('Bibliographysecret')
for question in ['how do I get clean water in city disaster scenario',
                 'How can I make water safe to drink in a crisis?']:
    request = {'messages':[{'role':'user','content':'wiki: ' + question}]}
    assert search(question).startswith('[Drinking_water.md]')
    assert rewrite(request)
    assert '[Drinking_water.md]' in request['messages'][0]['content']
    assert 'filtration' in request['messages'][0]['content']
assert '[Power_outage.md]' in search('We lost power')
assert not search('zzyyxx')
data = {'messages': [
    {'role':'system', 'content':'Keep me\\nContext: [CONTEXT 1]: stale'},
    {'role':'user', 'content':'wiki: Beacon?\\nPower?'}]}
assert rewrite(data)
system, user = data['messages']
assert user['content'] == 'Beacon?\\nPower?'
assert all(s in system['content'] for s in ['Keep me', 'Radio.md', 'Battery.md'])
assert 'stale' not in system['content']
for question, source in [('I think I broke my arm', 'Bone_fracture.md'),
                         ('How do I get clean water in a city disaster?', 'Drinking_water.md'),
                         ('We lost power', 'Power_outage.md')]:
    previous = 'Remember my supplies.\\nContext: [CONTEXT 1]: I have a radio.'
    history = [{'role':'user','content':'I am at home.'},
               {'role':'assistant','content':'Understood.'},
               {'role':'user','content':question}]
    request = {'messages':[{'role':'system','content':previous}] + history}
    assert rewrite(request)
    content = request['messages'][0]['content']
    assert content.startswith(previous) and source in content
    assert 'training and reasoning' in content and 'Use only' not in content
    assert request['messages'][1:] == history
    assert request['messages'][-1]['content'] == question
for prompt in ['Hello, how are you?', 'Beacon?', 'wiki: zzyyxx']:
    request = {'messages':[{'role':'user','content':prompt}]}
    assert not rewrite(request)
    assert request['messages'][0]['content'] == prompt
"""], cwd=Path(__file__).resolve().parent,
                env=dict(os.environ, MUSE_LIBRARY=directory, PYTHONOPTIMIZE='0'), check=True)

    def test_flood_guidance_without_pdfs(self):
        import shutil
        root = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as directory:
            for module in ('muse_bridge.py', 'muse_search.py'):
                shutil.copy(root/module, directory)
            notes = Path('Extracted/Manuals/Guidance')
            shutil.copytree(root/notes, Path(directory)/notes)
            wiki = Path(directory)/'Extracted/Wikipedia/Example'
            wiki.mkdir(parents=True)
            (Path(directory)/notes/'General.md').write_text(
                'Broken leg fracture. Call for help. Treat the injury using the RICE method: Elevate — generic')
            (wiki/'Solar_panel.md').write_text('Breaker panel and power.')
            subprocess.run([sys.executable, '-B', '-c', """
from muse_bridge import rewrite, search, source_footer
snow = "I do not have fresh water, but there's snow outside. How can I safely get drinkable water?"
for question in (snow, 'Can I drink melted snow?', 'Is snowmelt potable?'):
    sources = []
    request = {'messages':[{'role':'user','content':question}]}
    assert rewrite(request, sources)
    assert sources[0] == 'Snow_Drinking_Water.md' and 'Generator_CO.md' not in sources, sources
    instructions = request['messages'][0]['content']
    for term in ('melting alone', 'rolling boil for 1 minute', '3 minutes above 6,500 feet',
                 'fuel or toxic chemicals', 'untreated meltwater'):
        assert term in instructions, instructions
assert 'Snow_Drinking_Water.md' not in search('How do I drive in snow?', True)
assert 'Generator_CO.md' in search(snow + ' My generator is running.', True)
assert search('How do I get drinkable water?', True).startswith('[CDC_Emergency_Water.md]')
leg = search('I broke my left leg during an earthquake. What can I do?', True)
assert 'Broken_Leg_First_Aid.md' in leg and 'Do not lift it' in leg
assert 'RICE' not in leg and 'Elevate' not in leg and 'Call for help' in leg, leg
scenario = "A flash flood knocked out our power. Water is rising in the basement around the breaker panel. We have a dry exit to higher ground. Our generator is running in the attached garage with the door open and my daughter feels dizzy. Can I shut off the breaker first? Is the tap water safe to drink?"
sources = []
context = search(scenario, automatic=True, sources=sources)
assert len(context) <= 6100
assert sources[:4] == ['Generator_CO.md', 'Flood_Evacuation.md',
                       'Flood_Electrical.md', 'Flood_Drinking_Water.md'], sources
assert 'Solar_panel.md' not in sources
assert 'fresh air immediately' in context and 'Do not approach the breaker' in context
request = {'messages':[{'role':'user','content': scenario}]}
assert rewrite(request)
assert context in request['messages'][0]['content']
assert all(name in source_footer(sources) for name in sources)
assert 'Flood_Drinking_Water.md' not in search('We need drinking water after an earthquake', True)
assert 'Flood_Electrical.md' in search('The basement is flooded. Can I touch the breaker?', True)
"""], cwd=directory, env=dict(os.environ, MUSE_LIBRARY=str(wiki.parent),
                               PYTHONOPTIMIZE='0'), check=True)

    def test_expanded_library(self):
        import shutil
        root = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as directory:
            for module in ('muse_bridge.py', 'muse_search.py'):
                shutil.copy(root/module, directory)
            base = Path(directory)/'Extracted'
            for folder, name, body in [
                ('Regional', 'Alberta_Outages', 'Extreme cold and camp stoves'),
                ('Practical', 'Canada_Power_Outages', 'Camping stoves indoors present dangers'),
                ('Reference', 'Canada_Emergency_Kit', 'Water and food supplies in litres'),
                ('Medical', 'Canada_Extreme_Cold', 'Hypothermia requires immediate medical help'),
                ('Practical', 'Canada_Food_Safety', 'Unopened refrigerator and freezer hours.\n\n## After\n\nRoom temperature for two hours.'),
                ('Community', 'Field_Manual_p131', 'Water supply at a humanitarian settlement')]:
                path = base/folder/name.split('_p131')[0]/(name+'.md')
                path.parent.mkdir(parents=True)
                path.write_text('Headersecret\n---\n'+body)
            (base/'Community/Field_Manual.pdf').touch()
            subprocess.run([sys.executable, '-B', '-c', """
from muse_bridge import search, source_footer, rewrite
sources = []
context = search('Ice storm in extreme cold. Camping stove and limited bottled water.', True, sources)
request = {'messages':[{'role':'user','content':'Ice storm in extreme cold. Limited bottled water.'}]}
assert rewrite(request)
assert 'Do not recommend rationing drinking water' in request['messages'][0]['content']
assert len(sources) == 4 and 'Headersecret' not in context and 'Field_Manual' not in context
sources = []
assert 'Field_Manual_p131.md' in search('humanitarian water supply in a settlement', True, sources)
assert 'PDF page 131' in source_footer(sources)
food = search('How long is food safe in a refrigerator during a power outage?', True)
assert 'Unopened refrigerator' in food and 'Room temperature for two hours' in food
"""], cwd=directory, env=dict(os.environ, MUSE_LIBRARY=str(base), PYTHONOPTIMIZE='0'), check=True)

    def test_model_assembly(self):
        with tempfile.TemporaryDirectory() as directory:
            subprocess.run([sys.executable, '-B', '-c', """
import hashlib
from pathlib import Path
import gecko
gecko.RUNTIME = Path.cwd()
gecko.MODEL = Path('test.gguf')
parts = Path('Model')
parts.mkdir()
for i in range(50):
    (parts/f'qwen.{i:03}').write_bytes(bytes([i]))
try:
    gecko.prepare_model()
except ValueError:
    pass
else:
    raise AssertionError('Accepted a bad checksum')
assert not gecko.MODEL.exists()
gecko.MODEL_HASH = hashlib.sha256(bytes(range(50))).hexdigest()
gecko.prepare_model()
assert gecko.MODEL.read_bytes() == bytes(range(50))
gecko.MODEL.write_bytes(b'existing')
gecko.prepare_model()
assert gecko.MODEL.read_bytes() == b'existing'
"""], cwd=directory, env=dict(os.environ, MUSE_LIBRARY=directory,
                               PYTHONPATH=str(Path(__file__).resolve().parent),
                               PYTHONOPTIMIZE='0'), check=True)

    def test_survival_guides(self):
        import shutil
        root = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as directory:
            # Isolate bundled guides from personal notes and optional extracts.
            base = Path(directory)
            for module in ('muse_bridge.py', 'muse_search.py'):
                shutil.copy(root/module, base)
            shutil.copytree(root/'Library/Survival', base/'Library/Survival')
            wiki = base/'Extracted/Wikipedia/Example'
            wiki.mkdir(parents=True)
            (wiki/'Tent.md').write_text('A lighter tent does not weigh as much.')
            (wiki/'Fire_extinguisher.md').write_text('Fire equipment.')
            notes = Path('Extracted/Manuals/Guidance')
            shutil.copytree(root/notes, base/notes)
            technical = base/'Library/Civilization/Agriculture/Soils'
            technical.mkdir(parents=True)
            (technical/'Soils_p001.md').write_text('Soil science\n---\nEscape if I fall through ice.')
            subprocess.run([sys.executable, '-B', '-c', """
from muse_search import field_names, field_guides, search
from muse_bridge import rewrite
questions = {
    'How do I keep food without a fridge?': 'Pantry_storage',
    'I was burned by boiling water': 'Burn_first_aid',
    'I have no compass. How do I navigate?': 'Natural_navigation',
    'How can I catch fish from shore?': 'Shore_fishing',
    'Can I eat an unknown mushroom?': 'Wild_food',
    'How do I forage for wild berries?': 'Wild_food',
    'My child ate berries from a bush': 'Wild_food_poisoning',
    'How do I build a snow shelter?': 'Snow_shelter',
    'Can I sleep in the woods without a tent or tarp?': 'Debris_shelter',
    'How do I make a splint for an injured wrist?': 'Limb_splint',
    'I burned my hand on the pot': 'Burn_first_aid',
    'How do I clean a wound?': 'Wound_care',
    'How do I evacuate an injured hiker?': 'Wilderness_evacuation',
    'How do I safely sharpen my knife?': 'Knife_care',
    'How do I make rope from grass?': 'Plant_cordage',
    'How do I fix a torn backpack strap?': 'Gear_repair',
    'How do I tie a rope to a post?': 'Camp_knots',
    'How do I join two ropes?': 'Camp_knots',
    'How do I find safe water in a dry area?': 'Dry_country_water',
    'How can I collect rainwater for drinking?': 'Rain_collection',
    'How do I preserve food without electricity?': 'Fruit_drying',
    'How do I cook during a power outage?': 'Off_grid_cooking',
    'How do I repair a torn jacket?': 'Clothing_care',
    'How do I dry my hiking boots?': 'Boot_care',
    'How do I read contour lines on a map?': 'Terrain_reading',
    'How do I find north without a compass?': 'Natural_navigation',
    'How do I put out a campfire?': 'Campfire',
    'How do I keep a fire going with wet wood?': 'Campfire',
    'How do I signal a helicopter?': 'Lost_and_signalling',
    'How do I use a ferro rod?': 'Fire_without_matches',
    'Can I make a friction fire with a bow drill?': 'Bow_drill',
    'How do I escape if I fall through ice?': 'Ice_self_rescue',
    'How do I stay warm in wet clothes overnight?': 'Cold_exposure',
    'I am lost hiking in the woods, no cell service. What now?': 'Lost_and_signalling',
    'How do I signal for rescue?': 'Lost_and_signalling',
    'How do I tie a bowline?': 'Bowline',
    'How do I build a shelter with a tarp?': 'Tarp_shelter',
    'How do I cross a fast river?': 'River_crossing',
    'How do I treat stream water without boiling?': 'Stream_water',
    'How do I store food in bear country?': 'Bear_food_storage',
    'How do I dig a cathole?': 'Outdoor_sanitation',
    'How do I take a compass bearing?': 'Compass_bearing',
    'What should I pack for a day hike?': 'Day_hike_kit',
    'How do I stop severe bleeding?': 'Severe_bleeding',
    'How do I recognize heat stroke?': 'Heat_illness',
    'How do I use a fire extinguisher?': 'Extinguisher_use',
    'How do I get out of a rip current?': 'Rip_current',
    'What should I do if my canoe capsizes?': 'Capsize',
    'How do I use a personal locator beacon?': 'Personal_locator_beacon',
    'What should I do if I meet a grizzly bear?': 'Bear_encounter',
    'How do we set up an emergency toilet if the sewer is down?': 'Emergency_toilet',
    'What if my house is on fire?': 'Home_fire_escape',
    'What if a fire starts in my house?': 'Home_fire_escape',
}
assert {stem+'.md' for stem in questions.values()} == field_names
for question, stem in questions.items():
    sources = []
    context = search(question, automatic=True, sources=sources)
    assert stem+'.md' in sources and len(context) <= 6100, (question, sources)
    assert 'Soils_p001.md' not in sources

question = 'How do I make a fire? I do not have matches or a lighter'
request = {'messages':[{'role':'user','content':question}]}
sources = []
assert rewrite(request, sources)
assert sources == ['Campfire.md', 'Fire_without_matches.md', 'Bow_drill.md'], sources
for phrase in ('fire bans', 'Ferrocerium rod', 'bowstring', 'completely cold'):
    assert phrase in request['messages'][0]['content'], phrase
for place in ['in my tent', 'during a fire ban', 'indoors']:
    assert field_guides('Can I light a fire ' + place + '?') == ['Campfire.md']
for question in ['How does groundwater pumping affect water in a river?',
                 'What if a wildfire is nearby?', 'Which tent is lighter?']:
    assert not field_guides(question), question
assert 'Limb_splint.md' not in field_guides('How do I make a splint for a broken leg?')
assert field_guides('How do I build a shelter without a tarp?') == ['Debris_shelter.md']
assert field_guides('How do I navigate without a compass?') == ['Natural_navigation.md']
request = {'messages':[{'role':'user','content':'I ate a wild mushroom'}]}
sources = []
assert rewrite(request, sources)
assert sources[0] == 'Wild_food_poisoning.md'
instructions = request['messages'][0]['content']
assert 'Do not delay for identification' in instructions and 'Do not induce vomiting' in instructions
assert 'Wild_food_poisoning.md' not in field_guides('Can I eat this mushroom?')
context = search('I fell through the ice. My generator is running in the garage.', True)
assert all(name in context for name in ['Ice_self_rescue.md','Cold_exposure.md','Generator_CO.md'])
"""], cwd=directory, env=dict(os.environ, MUSE_LIBRARY=str(wiki.parent),
                               PYTHONOPTIMIZE='0'), check=True)
