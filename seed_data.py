"""Seed Ubuzima Hub with English, Kinyarwanda and French example content.

The script is safe to rerun: existing seeded rows are refreshed rather than
duplicated. Run it after ``manage.py migrate``:

    ../venv/bin/python seed_data.py

English remains the original content. Kinyarwanda and French translations are
stored in each model's translations JSONField. All condition text is educational
and is not a diagnosis. Sources point to authoritative public-health pages.
"""

import os
from datetime import date
from pathlib import Path

import django

BASE_DIR = Path(__file__).resolve().parent
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ubuzima_project.settings")
django.setup()

from ubuzima.models import Category, Condition, Organization, Reference  # noqa: E402

REVIEW_DATE = date(2026, 6, 30)

CATEGORIES = [
    {
        "name": "Infectious diseases",
        "icon": "🦠",
        "description": (
            "Illnesses caused by germs that can spread between people, through insects, "
            "or through contaminated food and water."
        ),
        "rw_name": "Indwara zandura",
        "rw_description": (
            "Indwara ziterwa na mikorobe zishobora kwanduzwa hagati y'abantu, n'udukoko, "
            "cyangwa ibiribwa n'amazi byanduye."
        ),
    },
    {
        "name": "Respiratory health",
        "icon": "🫁",
        "description": (
            "Conditions that affect the nose, throat, airways and lungs, and the way the "
            "body takes in oxygen."
        ),
        "rw_name": "Ubuzima bw'ubuhumekero",
        "rw_description": (
            "Indwara zibasira inose, umuhogo, imiyoboro y'ubuhumekero n'ibihaha, n'uko "
            "umubiri ufata ogisijeni."
        ),
    },
    {
        "name": "Chronic conditions",
        "icon": "❤️",
        "description": (
            "Long-term conditions that need ongoing care, monitoring and healthy daily habits."
        ),
        "rw_name": "Indwara zidakira",
        "rw_description": (
            "Indwara zimara igihe kirekire kandi zisaba kwitabwaho, kugenzurwa buri gihe "
            "n'imibereho myiza ya buri munsi."
        ),
    },
    {
        "name": "Digestive health",
        "icon": "🥗",
        "description": (
            "Conditions of the stomach, intestines and organs that help the body absorb "
            "nutrients and remove waste."
        ),
        "rw_name": "Ubuzima bw'igogora",
        "rw_description": (
            "Indwara z'igifu, amatumbo n'ingingo zifasha umubiri gukuramo intungamubiri "
            "no kuvanaho imyanda."
        ),
    },
]

CONDITIONS = [
    {
        "name": "Malaria",
        "category": "Infectious diseases",
        "summary": (
            "Malaria is a parasitic infection spread by the bite of an infected Anopheles "
            "mosquito. It is preventable and treatable when found early."
        ),
        "body_system": "Blood and liver",
        "symptoms": (
            "Fever, chills, sweating, headache, muscle aches and tiredness. Symptoms can "
            "look like other illnesses, so a blood test is needed."
        ),
        "causes": (
            "Plasmodium parasites carried by certain mosquitoes enter the bloodstream "
            "during a bite."
        ),
        "risk_factors": (
            "Living in or travelling to areas where malaria is common, sleeping without a "
            "treated net, and waiting too long before seeking care."
        ),
        "effects": (
            "Untreated malaria can lead to severe anaemia, breathing difficulty, confusion, "
            "organ problems or death."
        ),
        "prevention": (
            "Sleep under an insecticide-treated net, use repellent, remove standing water, "
            "and follow local health advice about preventive medicines."
        ),
        "misconceptions": (
            "Myth: malaria is caused by cold weather or by eating certain foods."
        ),
        "facts": (
            "Fact: malaria is caused by a parasite spread through the bite of an infected "
            "mosquito; a blood test confirms the diagnosis."
        ),
        "more_details": (
            "After a bite, the parasite first develops in the liver, then infects red blood "
            "cells. This is why fever can return in cycles. Different Plasmodium species "
            "can cause different patterns of illness."
        ),
        "professional_help": (
            "Seek testing promptly if fever develops during or after travel to a malaria "
            "area. Severe symptoms such as difficulty breathing or confusion need urgent care."
        ),
        "rw_name": "Malariya",
        "rw_summary": (
            "Malariya ni indwara iterwa na parasite ikwirakwizwa n'ukuruma kw'umubu wa "
            "Anopheles wanduye. Irindwa kandi ivurwa igihe yabonetse kare."
        ),
        "rw_body_system": "Maraso n'umwijima",
        "rw_symptoms": (
            "Umuriro, ubukonje, kwitsa, kubabara umutwe, kubabara imitsi no kunywiwa. "
            "Ibimenyetso bishobora kumera nk'iby'izindi ndwara, bityo hakenewe isuzuma "
            "rya maraso."
        ),
        "rw_causes": (
            "Parasite ya Plasmodium itwarwa n'umubu runaka yinjira mu maraso igihe umubu "
            "uromye."
        ),
        "rw_risk_factors": (
            "Kuba cyangwa kugenda mu duce malariya ikunda kwibasira, kuryama mu buriri "
            "bufite umuti, no kutabona ubuvuzi kare."
        ),
        "rw_effects": (
            "Malariya itavuwe ishobora kuzana amaraso make cyane, kubura ubuhumekero, "
            "kuvurungana, ibibazo by'ingingo cyangwa gupfa."
        ),
        "rw_prevention": (
            "Kuryama mu buriri bufite umuti w'udukoko, gukoresha umuti w'ubu, kuvanaho "
            "amazi ahagaze, no gukurikiza inama z'ubuzima ku miti yo kwirinda."
        ),
        "rw_misconceptions": (
            "Imyumvire ikosa: malariya iterwa n'imbeho cyangwa kurya ibiribwa runaka."
        ),
        "rw_facts": (
            "Ukuri: malariya iterwa na parasite ikwirakwizwa n'ukuruma kw'umubu wanduye; "
            "isuzuma ry'amaraso riyemeza."
        ),
        "rw_more_details": (
            "Nyuma yo kurumwa, parasite ibanza gukura mu mwijima, hanyuma yinjira mu "
            "maraso atukura. Ni yo mpamvu umuriro ushobora kugaruka mu byiciro. Ubwoko "
            "butandukanye bwa Plasmodium bushobora kugira uburyo butandukanye bwo kurwara."
        ),
        "rw_professional_help": (
            "Bona isuzuma vuba niba umuriro wadutse mu gihe cyangwa nyuma y'urugendo mu "
            "duce dufite malariya. Kubura ubuhumekero cyangwa kuvurungana bisaba ubuvuzi "
            "bwihuse."
        ),
    },
    {
        "name": "Influenza (flu)",
        "category": "Respiratory health",
        "summary": (
            "Influenza is a contagious viral infection of the nose, throat and lungs. Most "
            "people recover, but young children, older adults and people with long-term "
            "conditions are at higher risk of complications."
        ),
        "body_system": "Nose, throat and lungs",
        "symptoms": (
            "Sudden fever, cough, sore throat, body aches, headache and tiredness. Symptoms "
            "often begin more abruptly than a common cold."
        ),
        "causes": (
            "Influenza viruses spread through respiratory droplets when an infected person "
            "coughs or sneezes, and through contaminated hands or surfaces."
        ),
        "risk_factors": (
            "Seasonal exposure, crowded indoor spaces, weakened immunity and not being "
            "vaccinated when vaccination is recommended."
        ),
        "effects": (
            "Most illnesses are mild, but flu can lead to pneumonia, dehydration or "
            "worsening of existing heart or lung conditions."
        ),
        "prevention": (
            "Annual vaccination where recommended, hand washing, covering coughs, good "
            "ventilation and staying home when ill."
        ),
        "misconceptions": "Myth: the flu is the same as a common cold.",
        "facts": (
            "Fact: flu usually starts suddenly and often includes fever and body aches; a "
            "cold is generally milder."
        ),
        "more_details": (
            "Influenza viruses change over time, which is why vaccines are updated each "
            "season. Antiviral medicines may be considered for people at higher risk, "
            "especially when started early."
        ),
        "professional_help": (
            "Contact a clinician if breathing becomes difficult, if a high fever persists, "
            "or if the person is in a higher-risk group."
        ),
        "rw_name": "Ibinyabuzima by'Ibihe (Flu)",
        "rw_summary": (
            "Ibinyabuzima by'ibihe ni indwara yandura ikwirakwizwa mu nose, umuhogo "
            "n'ibihaha. Abenshi bamererwa neza, ariko abana bato, abakuze n'abafite indwara "
            "zidakira bahura n'ibibazo byinshi."
        ),
        "rw_body_system": "Inose, umuhogo n'ibihaha",
        "rw_symptoms": (
            "Umuriro utunguranye, inkorora, kubabara umuhogo, kubabara imitsi, kubabara "
            "umutwe no kunywiwa. Ibimenyetso bitangira vuba kuruta iby'umuhogo usanzwe."
        ),
        "rw_causes": (
            "Virusi y'ibinyabuzima by'ibihe ikwirakwizwa n'ubusyu bw'umwuka igihe umuntu "
            "wanduye akorora cyangwa asniza, cyangwa hakoreshejwe amaboko n'ibyo akoresha."
        ),
        "rw_risk_factors": (
            "Kwegerana mu byumba bifunze, kuba umubiri ufite ubudahangarwa buke, no kutahabwa "
            "urukingo igihe rwasabwa."
        ),
        "rw_effects": (
            "Indwara nyinshi ziba ntoya, ariko flu ishobora kuzana ukuduka kw'ibihaha, "
            "kubura amazi mu mubiri cyangwa kongera ibibazo by'umutima n'ubuhumekero."
        ),
        "rw_prevention": (
            "Guhabwa urukingo buri mwaka igihe rwasabwa, koga amaboko, gufunga umunwa "
            "igihe ukorora, guhumekereza neza no kuguma mu rugo urwaye."
        ),
        "rw_misconceptions": "Imyumvire ikosa: flu ni umuhogo usanzwe.",
        "rw_facts": (
            "Ukuri: flu itangira vuba kandi ikunze kuzana umuriro n'ububabare bw'imitsi; "
            "umuhogo usanzwe uba woroshye."
        ),
        "rw_more_details": (
            "Virusi y'flu ihinduka uko igihe gihita, ni yo mpamvu urukingo ruvugururwa buri "
            "gihe. Imiti igabanya virusi ishobora gufasha abari mu kaga cyane cyane "
            "igitangiranye kare."
        ),
        "rw_professional_help": (
            "Bona muganga niba ubuhumekero bugoranye, umuriro mwinshi ukomeje, cyangwa "
            "umuntu ari mu itsinda ry'ibaga."
        ),
    },
    {
        "name": "Asthma",
        "category": "Respiratory health",
        "summary": (
            "Asthma is a long-term condition in which the airways become inflamed and "
            "narrow, causing episodes of wheezing, coughing and breathlessness."
        ),
        "body_system": "Airways and lungs",
        "symptoms": (
            "Wheezing, coughing (often at night), chest tightness and shortness of breath. "
            "Symptoms can vary from day to day."
        ),
        "causes": (
            "Asthma develops from a mix of genetic and environmental factors. Episodes may "
            "be triggered by allergens, smoke, exercise, cold air or infections."
        ),
        "risk_factors": (
            "A family history of asthma, allergies, smoking or second-hand smoke, and "
            "repeated respiratory infections."
        ),
        "effects": (
            "Poorly controlled asthma can limit activity, disturb sleep and lead to severe "
            "attacks that require emergency care."
        ),
        "prevention": (
            "Avoid known triggers, use prescribed controller medicines as directed, keep a "
            "reliever available and review the treatment plan regularly."
        ),
        "misconceptions": (
            "Myth: people with asthma can never take part in sport or physical activity."
        ),
        "facts": (
            "Fact: with good control, many people with asthma exercise regularly and live "
            "active lives."
        ),
        "more_details": (
            "Chronic inflammation makes the airways sensitive. During an attack, the muscle "
            "around them tightens and the lining swells. Controller and quick-relief "
            "medicines have different roles."
        ),
        "professional_help": (
            "Seek urgent help if breathlessness is severe, if speaking is difficult, or if a "
            "reliever medicine is not helping."
        ),
        "rw_name": "Asima",
        "rw_summary": (
            "Asima ni indwara idakira aho imiyoboro y'ubuhumekero yubyibwe kandi igakara, "
            "bigatera ukugotoba, inkorora no kubura ubuhumekero."
        ),
        "rw_body_system": "Imiyoboro y'ubuhumekero n'ibihaha",
        "rw_symptoms": (
            "Ukugotoba, inkorora (akenshi nijoro), kumva isharara mu gituza no kubura "
            "ubuhumekero. Ibimenyetso bishobora guhinduka ku munsi."
        ),
        "rw_causes": (
            "Asima ivuka ku kuvanga ibintu by'umurage n'ibidukikije. Ibitera ibibazo "
            "bishobora kuba ivumbi, umwotsi, imyitozo ngororamubiri, imbeho cyangwa indwara."
        ),
        "rw_risk_factors": (
            "Kuba mu muryango ufite asima, allergies, kuyubagiza umwotsi w'itabi, no "
            "kurwara indwara z'ubuhumekero kenshi."
        ),
        "rw_effects": (
            "Asima itagenzurwa neza ishobora kubuza gukora ibikorwa, kuvutsa uburyohe "
            "bw'ubuzima no kuzana ibitero bikomeye bisaba ubuvuzi bwihuse."
        ),
        "rw_prevention": (
            "Kwirinda ibintu bizwi bitanga ibibazo, gukoresha imiti yagenwe na muganga "
            "nk'uko yateganyijwe, kugira umuti w'ubuhumekero hafi no kugenzura gahunda "
            "y'ubuvuzi buri gihe."
        ),
        "rw_misconceptions": (
            "Imyumvire ikosa: abafite asima ntibabasha gukora imyitozo ngororamubiri."
        ),
        "rw_facts": (
            "Ukuri: asima igenzurwa neza, abantu benshi bakora imyitozo kandi babayeho "
            "ubuzima bukora."
        ),
        "rw_more_details": (
            "Kubyibwa k'igihe kirekire bituma imiyoboro y'ubuhumekero iba yoroshye kwibabaza. "
            "Mu gitero, itsamba riyikikije rikara kandi imbere rirubyibwa. Imiti "
            "irinda n'iyihutisha ubuhumekero bifite uruhare rutandukanye."
        ),
        "rw_professional_help": (
            "Saba ubuvuzi bwihuse niba kubura ubuhumekero bikomeye, kuvuga bigoranye, "
            "cyangwa umuti w'ubuhumekero utagira akamaro."
        ),
    },
    {
        "name": "Hypertension (high blood pressure)",
        "category": "Chronic conditions",
        "summary": (
            "Hypertension means blood pressure that stays too high over time. It often has "
            "no symptoms, but it raises the risk of heart attack, stroke and kidney disease."
        ),
        "body_system": "Heart and blood vessels",
        "symptoms": (
            "Usually no symptoms. Some people have headaches, dizziness or nosebleeds, but "
            "these are not reliable signs."
        ),
        "causes": (
            "For most adults, the cause is a mix of genetics, age, salt intake, weight, "
            "physical activity and other health conditions."
        ),
        "risk_factors": (
            "High salt intake, excess weight, low physical activity, tobacco, harmful alcohol "
            "use, stress and a family history of hypertension."
        ),
        "effects": (
            "Over years, high pressure can damage the heart, brain, kidneys and eyes, even "
            "when no symptoms are felt."
        ),
        "prevention": (
            "Reduce salt, eat more fruits and vegetables, be active, maintain a healthy "
            "weight, avoid tobacco and limit alcohol."
        ),
        "misconceptions": (
            "Myth: if you feel fine, your blood pressure must be normal."
        ),
        "facts": (
            "Fact: hypertension is usually silent; regular measurement is the only reliable "
            "way to know your blood pressure."
        ),
        "more_details": (
            "Blood pressure is written as two numbers, for example 120/80 mmHg. The top "
            "number is pressure when the heart beats; the lower number is pressure between "
            "beats. Treatment decisions depend on repeated readings and overall risk."
        ),
        "professional_help": (
            "Have your blood pressure checked regularly. Seek care for very high readings "
            "with chest pain, breathlessness, weakness or vision changes."
        ),
        "rw_name": "Umuvuduko w'amaraso mwinshi",
        "rw_summary": (
            "Umuvuduko w'amaraso mwinshi ni uko amaraso akomeza kugira ingufu nyinshi "
            "igihe kirekire. Ubusanzwe ntibigaragaza ibimenyetso, ariko wongera ibyago "
            "by'umutima, ubwonko n'impyiko."
        ),
        "rw_body_system": "Umutima n'imiyoboro y'amaraso",
        "rw_symptoms": (
            "Ubusanzwe nta bimenyetso. Bamwe babona kubabara umutwe, kuzungutswa cyangwa "
            "amaraso mu nkindo, ariko sibyo bipimo byizewe."
        ),
        "rw_causes": (
            "Ku bantu benshi, impamvu ni uruvange rw'umurage, imyaka, ubunyu buke "
            "cyangwa bwinshi mu biribwa, ibiro, imyitozo ngororamubiri n'izindi ndwara."
        ),
        "rw_risk_factors": (
            "Kurya ubunyu bwinshi, kuba umubyibzi, kutagira imyitozo, kunywa itabi, "
            "kunywa inzoga nyinshi, guhangayika no kuba mu muryango ufite umuvuduko "
            "w'amaraso mwinshi."
        ),
        "rw_effects": (
            "Mu myaka, umuvuduko mwinshi ushobora kwangiza umutima, ubwonko, impyiko "
            "n'amaso n'ubwo utabona ibimenyetso."
        ),
        "rw_prevention": (
            "Kugabanya ubunyu, kurya imbuto n'imboga, gukora imyitozo, kugira ibiro "
            "bikwiye, kureka itabi no kugabanya inzoga."
        ),
        "rw_misconceptions": (
            "Imyumvire ikosa: niba wumva ugutoya neza, umuvuduko wawe usize urutonde."
        ),
        "rw_facts": (
            "Ukuri: umuvuduko w'amaraso mwinshi uba udatanga ibimenyetso; kuwupima buri "
            "gihe ni yo nzira yizewe yo kuwumenya."
        ),
        "rw_more_details": (
            "Umuvuduko wandikwa n'ibibazo bibiri, urugero 120/80 mmHg. Iya mbere ni "
            "ingufu amaraso afite igihe umutima utera, iya kabiri ni hagati y'ubute. "
            "Ubuvuzi bushingira ku bipimo byinshi n'ibyago byose."
        ),
        "rw_professional_help": (
            "Pimisha umuvuduko w'amaraso buri gihe. Saba ubuvuzi niba ibipimo biri hejuru "
            "cyane kandi hari ububabare bw'igituza, kubura ubuhumekero, kugwingira cyangwa "
            "impinduka mu maso."
        ),
    },
    {
        "name": "Type 2 diabetes",
        "category": "Chronic conditions",
        "summary": (
            "Type 2 diabetes is a long-term condition where the body has difficulty using "
            "insulin well, leading to high blood sugar. It can be managed with lifestyle "
            "changes, medicines and regular checks."
        ),
        "body_system": "Metabolism and blood vessels",
        "symptoms": (
            "Increased thirst, passing urine often, tiredness, blurred vision and slow "
            "healing of wounds. Some people have no symptoms at first."
        ),
        "causes": (
            "The body becomes resistant to insulin and later may not make enough insulin. "
            "Genetics, excess weight and low activity all contribute."
        ),
       , guhumekereza neza no kuguma mu rugo urwaye."
        ),
        "rw_misconceptions": "Imyumvire ikosa: flu ni umuhogo usanzwe.",
        "rw_facts": (
            "Ukuri: flu itangira vuba kandi ikunze kuzana umuriro n'ububabare bw'imitsi; "
            "umuhogo usanzwe uba woroshye."
        ),
        "rw_more_details": (
            "Virusi y'flu ihinduka uko igihe gihita, ni yo mpamvu urukingo ruvugururwa buri "
            "gihe. Imiti igabanya virusi ishobora gufasha abari mu kaga cyane cyane "
            "igitangiranye kare."
        ),
        "rw_professional_help": (
            "Bona muganga niba ubuhumekero bugoranye, umuriro mwinshi ukomeje, cyangwa "
            "umuntu ari mu itsinda ry'ibaga."
        ),
    },
    {
        "name": "Asthma",
        "category": "Respiratory health",
        "summary": (
            "Asthma is a long-term condition in which the airways become inflamed and "
            "narrow, causing episodes of wheezing, coughing and breathlessness."
        ),
        "body_system": "Airways and lungs",
        "symptoms": (
            "Wheezing, coughing (often at night), chest tightness and shortness of breath. "
            "Symptoms can vary from day to day."
        ),
        "causes": (
            "Asthma develops from a mix of genetic and environmental factors. Episodes may "
            "be triggered by allergens, smoke, exercise, cold air or infections."
        ),
        "risk_factors": (
            "A family history of asthma, allergies, smoking or second-hand smoke, and "
            "repeated respiratory infections."
        ),
        "effects": (
            "Poorly controlled asthma can limit activity, disturb sleep and lead to severe "
            "attacks that require emergency care."
        ),
        "prevention": (
            "Avoid known triggers, use prescribed controller medicines as directed, keep a "
            "reliever available and review the treatment plan regularly."
        ),
        "misconceptions": (
            "Myth: people with asthma can never take part in sport or physical activity."
        ),
        "facts": (
            "Fact: with good control, many people with asthma exercise regularly and live "
            "active lives."
        ),
        "more_details": (
            "Chronic inflammation makes the airways sensitive. During an attack, the muscle "
            "around them tightens and the lining swells. Controller and quick-relief "
            "medicines have different roles."
        ),
        "professional_help": (
            "Seek urgent help if breathlessness is severe, if speaking is difficult, or if a "
            "reliever medicine is not helping."
        ),
        "rw_name": "Asima",
        "rw_summary": (
            "Asima ni indwara idakira aho imiyoboro y'ubuhumekero yubyibwe kandi igakara, "
            "bigatera ukugotoba, inkorora no kubura ubuhumekero."
        ),
        "rw_body_system": "Imiyoboro y'ubuhumekero n'ibihaha",
        "rw_symptoms": (
            "Ukugotoba, inkorora (akenshi nijoro), kumva isharara mu gituza no kubura "
            "ubuhumekero. Ibimenyetso bishobora guhinduka ku munsi."
        ),
        "rw_causes": (
            "Asima ivuka ku kuvanga ibintu by'umurage n'ibidukikije. Ibitera ibibazo "
            "bishobora kuba ivumbi, umwotsi, imyitozo ngororamubiri, imbeho cyangwa indwara."
        ),
        "rw_risk_factors": (
            "Kuba mu muryango ufite asima, allergies, kuyubagiza umwotsi w'itabi, no "
            "kurwara indwara z'ubuhumekero kenshi."
        ),
        "rw_effects": (
            "Asima itagenzurwa neza ishobora kubuza gukora ibikorwa, kuvutsa uburyohe "
            "bw'ubuzima no kuzana ibitero bikomeye bisaba ubuvuzi bwihuse."
        ),
        "rw_prevention": (
            "Kwirinda ibintu bizwi bitanga ibibazo, gukoresha imiti yagenwe na muganga "
            "nk'uko yateganyijwe, kugira umuti w'ubuhumekero hafi no kugenzura gahunda "
            "y'ubuvuzi buri gihe."
        ),
        "rw_misconceptions": (
            "Imyumvire ikosa: abafite asima ntibabasha gukora imyitozo ngororamubiri."
        ),
        "rw_facts": (
            "Ukuri: asima igenzurwa neza, abantu benshi bakora imyitozo kandi babayeho "
            "ubuzima bukora."
        ),
        "rw_more_details": (
            "Kubyibwa k'igihe kirekire bituma imiyoboro y'ubuhumekero iba yoroshye kwibabaza. "
            "Mu gitero, itsamba riyikikije rikara kandi imbere rirubyibwa. Imiti "
            "irinda n'iyihutisha ubuhumekero bifite uruhare rutandukanye."
        ),
        "rw_professional_help": (
            "Saba ubuvuzi bwihuse niba kubura ubuhumekero bikomeye, kuvuga bigoranye, "
            "cyangwa umuti w'ubuhumekero utagira akamaro."
        ),
    },
    {
        "name": "Hypertension (high blood pressure)",
        "category": "Chronic conditions",
        "summary": (
            "Hypertension means blood pressure that stays too high over time. It often has "
            "no symptoms, but it raises the risk of heart attack, stroke and kidney disease."
        ),
        "body_system": "Heart and blood vessels",
        "symptoms": (
            "Usually no symptoms. Some people have headaches, dizziness or nosebleeds, but "
            "these are not reliable signs."
        ),
        "causes": (
            "For most adults, the cause is a mix of genetics, age, salt intake, weight, "
            "physical activity and other health conditions."
        ),
        "risk_factors": (
            "High salt intake, excess weight, low physical activity, tobacco, harmful alcohol "
            "use, stress and a family history of hypertension."
        ),
        "effects": (
            "Over years, high pressure can damage the heart, brain, kidneys and eyes, even "
            "when no symptoms are felt."
        ),
        "prevention": (
            "Reduce salt, eat more fruits and vegetables, be active, maintain a healthy "
            "weight, avoid tobacco and limit alcohol."
        ),
        "misconceptions": (
            "Myth: if you feel fine, your blood pressure must be normal."
        ),
        "facts": (
            "Fact: hypertension is usually silent; regular measurement is the only reliable "
            "way to know your blood pressure."
        ),
        "more_details": (
            "Blood pressure is written as two numbers, for example 120/80 mmHg. The top "
            "number is pressure when the heart beats; the lower number is pressure between "
            "beats. Treatment decisions depend on repeated readings and overall risk."
        ),
        "professional_help": (
            "Have your blood pressure checked regularly. Seek care for very high readings "
            "with chest pain, breathlessness, weakness or vision changes."
        ),
        "rw_name": "Umuvuduko w'amaraso mwinshi",
        "rw_summary": (
            "Umuvuduko w'amaraso mwinshi ni uko amaraso akomeza kugira ingufu nyinshi "
            "igihe kirekire. Ubusanzwe ntibigaragaza ibimenyetso, ariko wongera ibyago "
            "by'umutima, ubwonko n'impyiko."
        ),
        "rw_body_system": "Umutima n'imiyoboro y'amaraso",
        "rw_symptoms": (
            "Ubusanzwe nta bimenyetso. Bamwe babona kubabara umutwe, kuzungutswa cyangwa "
            "amaraso mu nkindo, ariko sibyo bipimo byizewe."
        ),
        "rw_causes": (
            "Ku bantu benshi, impamvu ni uruvange rw'umurage, imyaka, ubunyu buke "
            "cyangwa bwinshi mu biribwa, ibiro, imyitozo ngororamubiri n'izindi ndwara."
        ),
        "rw_risk_factors": (
            "Kurya ubunyu bwinshi, kuba umubyibzi, kutagira imyitozo, kunywa itabi, "
            "kunywa inzoga nyinshi, guhangayika no kuba mu muryango ufite umuvuduko "
            "w'amaraso mwinshi."
        ),
        "rw_effects": (
            "Mu myaka, umuvuduko mwinshi ushobora kwangiza umutima, ubwonko, impyiko "
            "n'amaso n'ubwo utabona ibimenyetso."
        ),
        "rw_prevention": (
            "Kugabanya ubunyu, kurya imbuto n'imboga, gukora imyitozo, kugira ibiro "
            "bikwiye, kureka itabi no kugabanya inzoga."
        ),
        "rw_misconceptions": (
            "Imyumvire ikosa: niba wumva ugutoya neza, umuvuduko wawe usize urutonde."
        ),
        "rw_facts": (
            "Ukuri: umuvuduko w'amaraso mwinshi uba udatanga ibimenyetso; kuwupima buri "
            "gihe ni yo nzira yizewe yo kuwumenya."
        ),
        "rw_more_details": (
            "Umuvuduko wandikwa n'ibibazo bibiri, urugero 120/80 mmHg. Iya mbere ni "
            "ingufu amaraso afite igihe umutima utera, iya kabiri ni hagati y'ubute. "
            "Ubuvuzi bushingira ku bipimo byinshi n'ibyago byose."
        ),
        "rw_professional_help": (
            "Pimisha umuvuduko w'amaraso buri gihe. Saba ubuvuzi niba ibipimo biri hejuru "
            "cyane kandi hari ububabare bw'igituza, kubura ubuhumekero, kugwingira cyangwa "
            "impinduka mu maso."
        ),
    },
    {
        "name": "Type 2 diabetes",
        "category": "Chronic conditions",
        "summary": (
            "Type 2 diabetes is a long-term condition where the body has difficulty using "
            "insulin well, leading to high blood sugar. It can be managed with lifestyle "
            "changes, medicines and regular checks."
        ),
        "body_system": "Metabolism and blood vessels",
        "symptoms": (
            "Increased thirst, passing urine often, tiredness, blurred vision and slow "
            "healing of wounds. Some people have no symptoms at first."
        ),
        "causes": (
            "The body becomes resistant to insulin and later may not make enough insulin. "
            "Genetics, excess weight and low activity all contribute."
        ),
        "risk_factors": (
            "Excess weight around the waist, a family history of diabetes, low physical "
            "activity, age, and a history of gestational diabetes."
        ),
        "effects": (
            "Over time, high blood sugar can affect the eyes, kidneys, nerves, heart and "
            "blood vessels."
        ),
        "prevention": (
            "Stay active, eat a balanced diet with fibre, limit sugary drinks, maintain a "
            "healthy weight and have regular check-ups."
        ),
        "misconceptions": (
            "Myth: diabetes is always caused by eating too much sugar."
        ),
        "facts": (
            "Fact: type 2 diabetes develops through several risk factors; sugar intake is "
            "only one part of the picture."
        ),
        "more_details": (
            "Insulin helps glucose move from the blood into cells. In type 2 diabetes, cells "
            "respond less well to insulin. Blood tests such as fasting glucose or HbA1c are "
            "used to diagnose and monitor it."
        ),
        "professional_help": (
            "Seek medical advice for symptoms or a raised blood test. Urgent care is needed "
            "for confusion, severe dehydration or loss of consciousness."
        ),
        "rw_name": "Diyabete yo mu bwoko bwa 2",
        "rw_summary": (
            "Diyabete yo mu bwoko bwa 2 ni indwara idakira aho umubiri ugira ikibazo "
            "cyo gukoresha insuline neza, bigatuma isukari mu maraso iza hejuru. "
            "Igenzurwa n'imibereho, imiti n'isuzuma buri gihe."
        ),
        "rw_body_system": "Uburyo umubiri ukoresha ibiribwa n'imiyoboro y'amaraso",
        "rw_symptoms": (
            "Kunywa inyota nyinshi, kwihuta k'inkari, kunywiwa, kutabona neza no "
            "kudakira vuba kw'ibikomere. Bamwe ntibabona ibimenyetso mu ntangiriro."
        ),
        "rw_causes": (
            "Umubiri uba udakira neza insuline, hanyuma ushobora kutayikora bihagije. "
            "Umurage, ibiro byinshi no kutagira imyitozo nabyo bigira uruhare."
        ),
        "rw_risk_factors": (
            "Ibiro byinshi cyane cyane mu nda, kuba mu muryango ufite diyabete, kutagira "
            "imyitozo, imyaka n'amateka ya diyabete yo mugihe cy'uburumbuke."
        ),
        "rw_effects": (
            "Uko igihe kigenda, isukari nyinshi mu maraso ishobora kwangiza amaso, "
            "impyiko, imitsi, umutima n'imiyoboro y'amaraso."
        ),
        "rw_prevention": (
            "Gukora imyitozo, kurya indyo yuzuye ifite fibre, kugabanya ibinyobwa "
            "bifite isukari, kugira ibiro bikwiye no kugira isuzuma buri gihe."
        ),
        "rw_misconceptions": (
            "Imyumvire ikosa: diyabete iterwa gusa no kurya isukari nyinshi."
        ),
        "rw_facts": (
            "Ukuri: diyabete yo mu bwoko bwa 2 ivuka ku bintu byinshi; isukari ni "
            "kimwe gusa mubyo bagenderaho."
        ),
        "rw_more_details": (
            "Insuline ifasha isukari kwinjira mu turemangingo. Muri diyabete yo mu bwoko "
            "bwa 2, uturemangingo ntidukira neza insuline. Isuzuma nka glucose y'amaraso "
            "ya mugitondo cyangwa HbA1c rikoreshwa mu kumenya no kugenzura indwara."
        ),
        "rw_professional_help": (
            "Bona muganga niba ubona ibimenyetso cyangwa isuzuma rya maraso ryaruta "
            "urugero. Ubuvuzi bwihuse bukenewe niba hari kuvurungana, kubura amazi "
            "cyane cyangwa kuba umuntu atazi ibiri kumubera."
        ),
    },
    {
        "name": "Diarrhoea",
        "category": "Digestive health",
        "summary": (
            "Diarrhoea means passing loose or watery stools more often than usual. Most "
            "cases are short-lived, but dehydration can be dangerous, especially in children."
        ),
        "body_system": "Stomach and intestines",
        "symptoms": (
            "Loose stools, abdominal cramps, nausea, vomiting and sometimes fever or blood "
            "in the stool."
        ),
        "causes": (
            "Viral or bacterial infections, contaminated food or water, and some medicines "
            "or digestive conditions."
        ),
        "risk_factors": (
            "Unsafe water, poor sanitation, eating food that was not cooked well and "
            "travelling to areas with limited water treatment."
        ),
        "effects": (
            "The main risk is dehydration and loss of salts. Severe dehydration can reduce "
            "blood flow to vital organs."
        ),
        "prevention": (
            "Drink safe water, wash hands, cook food thoroughly, keep food covered and use "
            "oral rehydration solution early when diarrhoea starts."
        ),
        "misconceptions": (
            "Myth: diarrhoea should always be stopped immediately with medicine."
        ),
        "facts": (
            "Fact: the body is removing infected material; replacing fluid and salts is the "
            "first priority."
        ),
        "more_details": (
            "Oral rehydration solution (ORS) contains the right balance of salt and glucose "
            "to help the body absorb water. Continuing feeding and breastfeeding is "
            "important during illness."
        ),
        "professional_help": (
            "Seek care for signs of dehydration, blood in stool, high fever, severe pain, or "
            "diarrhoea lasting more than a few days, especially in a child."
        ),
        "rw_name": "Kuhara",
        "rw_summary": (
            "Kuhara ni uko umuntu akuramo amatumbo yoroshye cyangwa y'amazi kenshi "
            "kuruta uko asanzwe. Henshi bigira igihe gito, ariko kubura amazi mu mubiri "
            "bishobora kuba byakaza cyane cyane ku bana."
        ),
        "rw_body_system": "Igifu n'amatumbo",
        "rw_symptoms": (
            "Amatumbo yoroshye, kubabara mu nda, kumva udasibia, kucyura no kugira "
            "umuriro cyangwa amaraso mu matumbo."
        ),
        "rw_causes": (
            "Indwara ziterwa na virusi cyangwa bagiteri, ibiribwa n'amazi byanduye, "
            "cyangwa imiti n'ibibazo by'igogora."
        ),
        "rw_risk_factors": (
            "Amazi adafite umutekano, isuku nke, kurya ibiryo bitaraguwe neza no "
            "kugenda mu duce dufite amazi adakoreshwa neza."
        ),
        "rw_effects": (
            "Ikibazo nyamukuru ni kubura amazi n'umunyu mu mubiri. Kubura amazi "
            "cyane kugabanya amaraso ageza ku ngingo z'ingenzi."
        ),
        "rw_prevention": (
            "Kunywa amazi yizewe, koga amaboko, guteka ibiryo neza, kubifunika no "
            "gutangira gufata ORS kare kuhara kutangira."
        ),
        "rw_misconceptions": (
            "Imyumvire ikosa: kuhara bigomba guhagarara buri gihe hakoreshejwe imiti."
        ),
        "rw_facts": (
            "Ukuri: umubiri ukuraho ibintu byanduye; kuzuza amazi n'umunyu nibyo "
            "bya mbere."
        ),
        "rw_more_details": (
            "ORS irimo umunyu na glucose mu rugero rufasha umubiri kwakira amazi. "
            "Gukomeza kurya no konsa igihe urwaye ni ingenzi."
        ),
        "rw_professional_help": (
            "Bona ubuvuzi niba ubona ibimenyetso byo kubura amazi, amaraso mu matumbo, "
            "umuriro mwinshi, ububabare bukomeye, cyangwa kuhara kumara insiku nyinshi, "
            "cyane cyane ku mwana."
        ),
    },
    {
        "name": "Tuberculosis (TB)",
        "category": "Infectious diseases",
        "summary": (
            "Tuberculosis is a bacterial infection that usually affects the lungs. It "
            "spreads through the air when an infected person coughs. TB is curable with the "
            "correct medicines taken for the full course."
        ),
        "body_system": "Lungs, but can affect other organs",
        "symptoms": (
            "A cough lasting more than two weeks, chest pain, fever, night sweats, weight "
            "loss and tiredness."
        ),
        "causes": (
            "Infection with Mycobacterium tuberculosis, usually inhaled from the air "
            "after close, prolonged contact with an infectious person."
        ),
        "risk_factors": (
            "Close contact with someone who has infectious TB, weakened immunity, poor "
            "ventilation, crowded living conditions and malnutrition."
        ),
        "effects": (
            "If untreated, TB can damage the lungs and spread to other parts of the body. "
            "Stopping treatment early can lead to drug-resistant TB."
        ),
        "prevention": (
            "Early diagnosis and treatment, good ventilation, covering coughs, and "
            "preventive treatment for eligible high-risk people."
        ),
        "misconceptions": (
            "Myth: TB is always inherited or caused by bad food alone."
        ),
        "facts": (
            "Fact: TB is caused by a bacterium and spreads through the air; most infected "
            "people do not become sick."
        ),
        "more_details": (
            "TB bacteria can remain inactive in the body for years. Treatment uses several "
            "medicines over months, and symptoms often improve before the infection is "
            "fully cleared, so completing the course matters."
        ),
        "professional_help": (
            "Seek testing if a cough lasts more than two weeks or if you have been in close "
            "contact with a person who has TB."
        ),
        "rw_name": "Igiturika (TB)",
        "rw_summary": (
            "Igiturika ni indwara ya bagiteri ikunda kwibasira ibihaha. Ikwirakwizwa "
            "mu kirere umuntu wanduye akorora. Ivurwa neza niba imiti yose yafashwe "
            "kugeza ihereje."
        ),
        "rw_body_system": "Ibihaha, ariko ishobora kwibasira n'ibindi byingo",
        "rw_symptoms": (
            "Inkorora imara ibyumweru bibiri, kubabara mu gituza, umuriro, kwitsa nijoro, "
            "kugabanya ibiro no kunywiwa."
        ),
        "rw_causes": (
            "Kwandura bagiteri ya Mycobacterium tuberculosis, akenshi yinjira mu kirere "
            "nyuma yo kuba hafi cyane umuntu wanduye igihe kirekire."
        ),
        "rw_risk_factors": (
            "Kuba hafi y'umuntu ufite igiturika cyandura, ubudahangarwa buke, "
            "kubura umwuka uhagije, kwegerana cyane no kugira indyo idahagije."
        ),
        "rw_effects": (
            "Iyo itavuwe, ishobora kwangiza ibihaha no kwimukira mu bindi bice by'umubiri. "
            "Guhagarika imiti kare bituma indwara iba iwanga imiti."
        ),
        "rw_prevention": (
            "Kumenya no kuvura kare, guhumekereza neza, gufunga umunwa igihe ukorora, "
            "n'imiti yo kwirinda ku bantu bayikeneye."
        ),
        "rw_misconceptions": (
            "Imyumvire ikosa: igiturika gikomoka ku murage cyangwa ku biribwa gusa."
        ),
        "rw_facts": (
            "Ukuri: igiturika giterwa na bagiteri kandi gikwirakwizwa mu kirere; "
            "abenshi banduye ntibarwara."
        ),
        "rw_more_details": (
            "Bagiteri z'igiturika zishobora kuba zidafite ibikorwa mu mubiri imyaka "
            "myinshi. Uburere bukoresha imiti nyinshi mu mezi menshi, kandi ibimenyetso "
            "bishobora kugabanuka mbere y'uko indwara isi neza."
        ),
        "rw_professional_help": (
            "Bona isuzuma niba inkorora imara ibyumweru bibiri cyangwa niba wari hafi "
            "cyane y'umuntu ufite igiturika."
        ),
    },
    {
        "name": "COVID-19",
        "category": "Respiratory health",
        "summary": (
            "COVID-19 is a respiratory illness caused by the SARS-CoV-2 virus. Many people "
            "have mild symptoms, but it can be severe in older adults and people with "
            "long-term conditions."
        ),
        "body_system": "Nose, throat and lungs",
        "symptoms": (
            "Fever or chills, cough, sore throat, loss of taste or smell, tiredness, body "
            "aches and difficulty breathing."
        ),
        "causes": (
            "Infection with the SARS-CoV-2 virus, spread mainly through respiratory droplets "
            "and aerosols from an infected person."
        ),
        "risk_factors": (
            "Older age, long-term lung or heart conditions, weakened immunity, obesity and "
            "crowded indoor settings."
        ),
        "effects": (
            "Most people recover, but some develop pneumonia, low oxygen levels, blood "
            "clots or ongoing symptoms after the infection."
        ),
        "prevention": (
            "Stay up to date with vaccination where recommended, improve ventilation, wear "
            "a well-fitting mask in high-risk settings and stay home when sick."
        ),
        "misconceptions": (
            "Myth: only people with obvious symptoms can spread the virus."
        ),
        "facts": (
            "Fact: some people spread the virus without feeling sick, which is why "
            "ventilation and testing matter."
        ),
        "more_details": (
            "The virus mainly enters cells through a receptor called ACE2, which is common "
            "in the respiratory tract. New variants can spread more easily, so public-health "
            "advice is updated over time."
        ),
        "professional_help": (
            "Seek care for difficulty breathing, persistent chest pain, confusion, or if a "
            "person in a higher-risk group becomes ill."
        ),
        "rw_name": "COVID-19",
        "rw_summary": (
            "COVID-19 ni indwara y'ubuhumekero iterwa na virusi ya SARS-CoV-2. "
            "Abenshi baba n'ibimenyetso byoroheje, ariko ishobora kukaza abakuze "
            "n'abafite indwara zidakira."
        ),
        "rw_body_system": "Inose, umuhogo n'ibihaha",
        "rw_symptoms": (
            "Umuriro cyangwa ubukonje, inkorora, kubabara umuhogo, kubura uburyohe "
            "cyangwa impumuro, kunywiwa, kubabara imitsi no kubura ubuhumekero."
        ),
        "rw_causes": (
            "Kwandura virusi ya SARS-CoV-2, ikwirakwizwa cyane n'ubusyu bw'umwuka "
            "buturuka ku muntu wanduye."
        ),
        "rw_risk_factors": (
            "Kuba mukuru, kuba ufite indwara z'umutima n'ibihaha, ubudahangarwa buke, "
            "ibiro byinshi no kwegerana mu byumba bifunze."
        ),
        "rw_effects": (
            "Abenshi bamererwa neza, ariko bamwe babona ukuduka kw'ibihaha, ogisijeni "
            "ike mu maraso, amaraso akonje cyangwa ibimenyetso bikomeza nyuma y'indwara."
        ),
        "rw_prevention": (
            "Guhabwa urukingo igihe rwasabwa, guhumekereza neza, kwambara agapfukamunwa "
            "kabereye mu duce tw'ibaga no kuguma mu rugo urwaye."
        ),
        "rw_misconceptions": (
            "Imyumvire ikosa: ababona ibimenyetso gusa nibo bashobora kwanduza."
        ),
        "rw_facts": (
            "Ukuri: bamwe banduza n'ubwo batabona ibimenyetso, ni yo mpamvu guhumekereza "
            "no kwisuzuma bifite akamaro."
        ),
        "rw_more_details": (
            "Virusi yinjira mu turemangingo ikoresheje uburyo bwitwa ACE2 buboneka "
            "cyane mu nzira z'ubuhumekero. Imyandu mishya ishobora kwandura vuba, "
            "bityo inama z'ubuzima zivugururwa uko igihe gihita."
        ),
        "rw_professional_help": (
            "Bona ubuvuzi niba ubura ubuhumekero, ubabara umutima uko kose, uvuze "
            "ibitekerezo bidakwiriye, cyangwa umuntu uri mu kaga arwaye."
        ),
    },
]

ORGANIZATIONS = [
    {
        "name": "Ministry of Health — Rwanda",
        "country": "Rwanda",
        "location": "Kigali",
        "website": "https://moh.gov.rw/",
        "phone": "",
        "description": (
            "The Ministry of Health sets national health policy and shares public-health "
            "guidance, campaigns and service information for people in Rwanda."
        ),
        "services": (
            "National health strategy, disease prevention campaigns, health-service "
            "guidance and public notices."
        ),
        "rw_name": "Minisiteri y'Ubuzima — u Rwanda",
        "rw_country": "u Rwanda",
        "rw_location": "Kigali",
        "rw_description": (
            "Minisiteri y'Ubuzima ishyiraho politiki y'ubuzima y'igihugu kandi ikwirakwiza "
            "inama, ubukangurambaga n'amakuru kuri serivisi z'ubuzima mu Rwanda."
        ),
        "rw_services": (
            "Igenzura ry'ubuzima bw'igihugu, ubukangurambaga bwo kwirinda indwara, "
            "inama ku serivisi z'ubuzima n'imenyesha rya rubanda."
        ),
        "conditions": [
            "Malaria", "Influenza (flu)", "Asthma", "Hypertension (high blood pressure)",
            "Type 2 diabetes", "Diarrhoea", "Tuberculosis (TB)", "COVID-19",
        ],
    },
    {
        "name": "Rwanda Biomedical Centre",
        "country": "Rwanda",
        "location": "Kigali",
        "website": "https://www.rbc.gov.rw/",
        "phone": "",
        "description": (
            "The Rwanda Biomedical Centre supports national programmes for prevention, "
            "diagnosis, laboratory services and disease surveillance."
        ),
        "services": (
            "Laboratory testing, disease surveillance, national prevention programmes and "
            "health research."
        ),
        "rw_name": "Ikigo cy'Igihugu gishinzwe Ubuzima (RBC)",
        "rw_country": "u Rwanda",
        "rw_location": "Kigali",
        "rw_description": (
            "RBC ishyigikira gahunda z'igihugu zo kwirinda, gusuzuma, gukora isuzuma "
            "mu ma laboratwari no kugenzura indwara."
        ),
        "rw_services": (
            "Isuzuma rya laboratwari, kugenzura indwara, gahunda z'igihugu zo kwirinda "
            "n'ubushakashatsi bw'ubuzima."
        ),
        "conditions": [
            "Malaria", "Influenza (flu)", "Tuberculosis (TB)", "COVID-19",
            "Diarrhoea",
        ],
    },
    {
        "name": "World Health Organization",
        "country": "International",
        "location": "Geneva",
        "website": "https://www.who.int/",
        "phone": "",
        "description": (
            "WHO publishes evidence-based fact sheets, guidance and global recommendations "
            "on health conditions and prevention."
        ),
        "services": (
            "Fact sheets, technical guidance, surveillance reports and health education "
            "materials."
        ),
        "rw_name": "Umuryango w'Abibumbye w'Ubuzima (WHO)",
        "rw_country": "Mpuzamahanga",
        "rw_location": "Geneva",
        "rw_description": (
            "WHO isohora ibisobanuro by'ubuzima, inama n'ubuyobozi bishingiye ku "
            "bushakashatsi ku ndwara no kwirinda."
        ),
        "rw_services": (
            "Impapuro z'ibibi, inama za tekinike, raporo z'ugenzura n'ibikoresho "
            "byo kwigisha ubuzima."
        ),
        "conditions": [
            "Malaria", "Influenza (flu)", "Asthma", "Hypertension (high blood pressure)",
            "Type 2 diabetes", "Diarrhoea", "Tuberculosis (TB)", "COVID-19",
        ],
    },
    {
        "name": "UNICEF Rwanda",
        "country": "Rwanda",
        "location": "Kigali",
        "website": "https://www.unicef.org/rwanda/",
        "phone": "",
        "description": (
            "UNICEF works with partners on child health, nutrition, vaccination, water "
            "and sanitation, and family education."
        ),
        "services": (
            "Child-health programmes, nutrition support, vaccination outreach, safe water "
            "and sanitation, and parenting information."
        ),
        "rw_name": "UNICEF u Rwanda",
        "rw_country": "u Rwanda",
        "rw_location": "Kigali",
        "rw_description": (
            "UNICEF ikorana n'abafatanyabikorwa ku buzima bw'umwana, imirire, urukingo, "
            "amazi meza, isuku n'uburezi bw'imiryango."
        ),
        "rw_services": (
            "Gahunda z'ubuzima bw'umwana, gufasha mu mirire, urukingo rwegereye abantu, "
            "amazi meza n'isuku, n'amakuru ku kurera."
        ),
        "conditions": [
            "Malaria", "Influenza (flu)", "Diarrhoea", "COVID-19",
        ],
    },
]

SOURCES = {
    "Malaria": [
        ("WHO fact sheet: Malaria", "World Health Organization", "https://www.who.int/news-room/fact-sheets/detail/malaria"),
        ("CDC Malaria", "U.S. Centers for Disease Control and Prevention", "https://www.cdc.gov/malaria/"),
    ],
    "Influenza (flu)": [
        ("WHO fact sheet: Influenza (seasonal)", "World Health Organization", "https://www.who.int/news-room/fact-sheets/detail/influenza-(seasonal)"),
        ("CDC Flu", "U.S. Centers for Disease Control and Prevention", "https://www.cdc.gov/flu/"),
    ],
    "Asthma": [
        ("WHO fact sheet: Asthma", "World Health Organization", "https://www.who.int/news-room/fact-sheets/detail/asthma"),
        ("GINA: Global Initiative for Asthma", "GINA", "https://ginasthma.org/"),
    ],
    "Hypertension (high blood pressure)": [
        ("WHO fact sheet: Hypertension", "World Health Organization", "https://www.who.int/news-room/fact-sheets/detail/hypertension"),
        ("WHO: Salt reduction", "World Health Organization", "https://www.who.int/news-room/fact-sheets/detail/salt-reduction"),
    ],
    "Type 2 diabetes": [
        ("WHO fact sheet: Diabetes", "World Health Organization", "https://www.who.int/news-room/fact-sheets/detail/diabetes"),
        ("CDC Diabetes", "U.S. Centers for Disease Control and Prevention", "https://www.cdc.gov/diabetes/"),
    ],
    "Diarrhoea": [
        ("WHO fact sheet: Diarrhoeal disease", "World Health Organization", "https://www.who.int/news-room/fact-sheets/detail/diarrhoea"),
        ("UNICEF: Diarrhoea", "UNICEF", "https://www.unicef.org/health/diarrhoea"),
    ],
    "Tuberculosis (TB)": [
        ("WHO fact sheet: Tuberculosis", "World Health Organization", "https://www.who.int/news-room/fact-sheets/detail/tuberculosis"),
        ("CDC Tuberculosis", "U.S. Centers for Disease Control and Prevention", "https://www.cdc.gov/tb/"),
    ],
    "COVID-19": [
        ("WHO fact sheet: COVID-19", "World Health Organization", "https://www.who.int/news-room/fact-sheets/detail/covid-19"),
        ("WHO: COVID-19 advice for the public", "World Health Organization", "https://www.who.int/emergencies/diseases/novel-coronavirus-2019/advice-for-public"),
    ],
}

TRANSLATABLE_CONDITION_FIELDS = (
    "name", "summary", "body_system", "symptoms", "causes", "risk_factors",
    "effects", "prevention", "misconceptions", "facts", "more_details",
    "professional_help",
)


def build_translations(item, prefix, fields):
    """Collect ``rw_*`` keys from a seed item into the JSONField shape."""
    return {
        "rw": {
            field: item[f"{prefix}{field}"]
            for field in fields
            if item.get(f"{prefix}{field}")
        }
    }


def main():
    category_by_name = {}
    for item in CATEGORIES:
        category, _ = Category.objects.update_or_create(
            name=item["name"],
            defaults={
                "description": item["description"],
                "icon": item["icon"],
                "translations": build_translations(item, "rw_", ("name", "description")),
            },
        )
        category_by_name[category.name] = category

    condition_by_name = {}
    for item in CONDITIONS:
        defaults = {
            key: value
            for key, value in item.items()
            if key in TRANSLATABLE_CONDITION_FIELDS
        }
        defaults["category"] = category_by_name[item["category"]]
        defaults["last_reviewed"] = REVIEW_DATE
        defaults["translations"] = build_translations(
            item, "rw_", TRANSLATABLE_CONDITION_FIELDS
        )
        condition, _ = Condition.objects.update_or_create(
            name=item["name"], defaults=defaults
        )
        condition_by_name[condition.name] = condition

    for condition_name, sources in SOURCES.items():
        condition = condition_by_name[condition_name]
        for index, (title, publisher, url) in enumerate(sources, start=1):
            Reference.objects.update_or_create(
                condition=condition,
                title=title,
                defaults={
                    "publisher": publisher,
                    "url": url,
                    "year": 2026 - index,
                },
            )

    for item in ORGANIZATIONS:
        organization, _ = Organization.objects.update_or_create(
            name=item["name"],
            defaults={
                "country": item["country"],
                "location": item["location"],
                "website": item["website"],
                "phone": item["phone"],
                "description": item["description"],
                "services": item["services"],
                "translations": build_translations(
                    item, "rw_",
                    ("name", "country", "location", "description", "services"),
                ),
            },
        )
        organization.conditions.set(
            [condition_by_name[name] for name in item["conditions"]]
        )

    print(
        f"Seeded {Category.objects.count()} categories, "
        f"{Condition.objects.count()} conditions, "
        f"{Reference.objects.count()} sources and "
        f"{Organization.objects.count()} organizations."
    )


if __name__ == "__main__":
    main()
