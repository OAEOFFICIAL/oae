"""The 35 guides that were copied from the UNILAG guide: puts the right place on each, and removes UNILAG's slogan and catchment states.
Run: python3 tools/school_places.py"""
import html, os, re
from school_types import catchment, CARD
PLACES = {'ajayi': 'Oyo, Oyo State', 'alhikmah': 'Ilorin, Kwara State', 'babcock': 'Ilishan-Remo, Ogun State', 'bells': 'Ota, Ogun State', 'bingham': 'Karu, Nasarawa State', 'bowen': 'Iwo, Osun State', 'covenant': 'Ota, Ogun State',
          'iuo': 'Okada, Edo State', 'jabuo': 'Ikeji-Arakeji, Osun State', 'madonna': 'Okija, Anambra State', 'nile': 'Abuja, FCT', 'run': 'Ede, Osun State', 'abuad': 'Ado-Ekiti, Ekiti State', 'baze': 'Abuja, FCT',
          'bidapoly': 'Bida, Niger State', 'fedpolyidoani': 'Idoani, Ondo State', 'fedpolymubi': 'Mubi, Adamawa State', 'ibadanpoly': 'Ibadan, Oyo State', 'nekedepoly': 'Nekede, Imo State', 'offapoly': 'Offa, Kwara State', 'okopoly': 'Oko, Anambra State', 'rugipo': 'Owo, Ondo State',
          'aceondo': 'Ondo, Ondo State', 'alvan': 'Owerri, Imo State', 'eaebonyi': 'Ikwo, Ebonyi State', 'fceasaba': 'Asaba, Delta State', 'fcekano': 'Kano, Kano State', 'fceobudu': 'Obudu, Cross River State', 'fcepankshin': 'Pankshin, Plateau State', 'fcetakoka': 'Akoka, Lagos State', 'fcezaria': 'Zaria, Kaduna State', 'kscoe': 'Kafanchan, Kaduna State', 'mocped': 'Epe, Lagos State', 'eacoed': 'Oyo, Oyo State', 'lasustech': 'Ikorodu, Lagos State'}
if __name__ == '__main__':
    for i, place in PLACES.items():
        f = f'admission/schools/{i}.html'; t = open(f, encoding='utf-8', newline='').read()
        name = re.sub(r'\s+', ' ', re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)[1]).replace(' Admission Guide', '').strip(); kind = CARD.search(t)[2].strip()
        t = t.replace('</i> Akoka, Lagos State</span>', f'</i> {place}</span>').replace("the University of First Choice and the Nation's Pride", name)
        t = re.sub(r'[A-Z]+ utilizes catchment\.[^<]*', lambda m: catchment(kind), t); open(f, 'w', encoding='utf-8', newline='').write(t)
    print(len(PLACES), 'guides')
