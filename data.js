

const TESTS = [
 {
  "key": "lac",
  "num": 1,
  "name": "Lactometer",
  "sub": "Specific gravity · water · partial skimming",
  "use": "Determine the specific gravity of a milk sample, and from it detect adulteration by addition of water or by removal of fat (partial skimming).",
  "procedure": [
   "Fill a 250–500 ml measuring cylinder with milk",
   "Lower the lactometer gently and let it float freely",
   "Read the lactometer reading (L.R.) at the milk surface",
   "Measure the temperature: °C × 9/5 + 32 = …… °F",
   "Difference in temp. = °F − 60 = …… °F",
   "Difference in L.R. = temp. difference × 0.1 (add if above 60 °F, subtract if below)",
   "Corrected lactometer reading (C.L.R.) = L.R. ± difference",
   "Specific gravity = C.L.R./1000 + 1"
  ],
  "result": [
   "Specific gravity within the normal range → sample normal",
   "Lower than normal → water added",
   "Higher than normal → partial skimming"
  ],
  "judge": [
   [
    "Legal sp. gr. of ……… milk is …..…",
    "But, my sample sp. gr. is …….…",
    "So, my sample is normal, must be intended for further examination."
   ],
   [
    "Legal sp. gr. of ……… milk is …..…",
    "But, my sample sp. gr. is …….…",
    "So, my sample is adulterated by addition of water."
   ],
   [
    "Legal sp. gr. of ……… milk is …..…",
    "But, my sample sp. gr. is …….…",
    "So, my sample is adulterated by partial skimming."
   ]
  ],
  "note": "Your sheet leaves the legal specific-gravity values blank, so the judgement follows its three branches: normal, water added, partial skimming."
 },
 {
  "key": "ger",
  "num": 2,
  "name": "Gerber method",
  "sub": "Fat %",
  "use": "Determine the fat % of a milk sample, and so detect adulteration by partial skimming.",
  "procedure": [
   "10 ml Gerber sulphuric acid + 1 ml amyl alcohol + 11 ml of mixed milk into the butyrometer",
   "Dry the mouth of the butyrometer with filter paper",
   "Cork it",
   "Complete digestion and mixing (the milk turns dark brown)",
   "Centrifuge at 1500 r.p.m. for 3 minutes",
   "Read the fat column on the graduated neck"
  ],
  "result": [
   "Fat % = ………."
  ],
  "judge": [
   [
    "Legal fat % in ……… milk is …..…",
    "But, my sample fat % is …….…",
    "So, my sample is partially skimmed."
   ],
   [
    "Legal fat % in ……… milk is …..…",
    "But, my sample fat % is …….…",
    "So, my sample is normal."
   ]
  ],
  "note": "Significance: determining fat % in a milk sample, and detecting adulteration by partial skimming.",
  "principle": "Centrifugal force: when two liquids are swung together in the same tube, the heavier portion goes far away from the revolving centre and the lighter portion (fat) goes toward it."
 },
 {
  "key": "snf",
  "num": 3,
  "name": "SNF %",
  "sub": "Solids-not-fat · two worked examples",
  "use": "Determine SNF % of a milk sample, and detect adulteration by addition of water and/or partial skimming.",
  "procedure": [
   "Get the C.L.R. by lactometer (with temperature correction)",
   "Get the fat % by the Gerber method",
   "Total solids % = Fat % × 1.2 + C.L.R./4 + 0.25",
   "SNF % = Total solids % − Fat %"
  ],
  "result": [
   "CLR = ……… , Fat % = ………",
   "Total solids % = ………",
   "SNF % = ………"
  ],
  "note": "Significance: determining SNF %, and detecting adulteration by addition of water and/or partial skimming.",
  "examples": [
   {
    "title": "Ex.1 — C = 15 °C, L.R. = 20, fat = 3%",
    "lines": [
     "°C × 9/5 + 32 = 15 × 9/5 + 32 = 59 °F",
     "Difference in temp. = 59 − 60 = 1 °F",
     "Difference in L.R. = 1 × 0.1 = 0.1",
     "CLR = 20 − 0.1 = 19.9",
     "Total solids = 3 × 1.2 + 19.9/4 + 0.25 = 8.825%",
     "SNF = 8.825 − 3 = 5.825%"
    ],
    "judge": [
     "Fat 3% < legal 5.5% (buffalo) → adulterated by partial skimming",
     "SNF 5.825% < legal 8.75% → adulterated by addition of water",
     "Final: two types of adulteration — water added and partial skimming"
    ]
   },
   {
    "title": "Ex.2 — L.R. = 37, temp. = 27 °C, fat = 3%",
    "lines": [
     "27 × 9/5 + 32 = 80.6 °F",
     "Difference in temp. = 80.6 − 60 = 20.6 °F",
     "Difference in L.R. = 20.6 × 0.1 = 2.06",
     "CLR = 37 + 2.06 = 39.06",
     "Total solids = 3 × 1.2 + 39.06/4 + 0.25 = 13.62%",
     "SNF = 13.62 − 3 = 10.62%"
    ],
    "judge": [
     "Fat 3% < legal 5.5% → adulterated by partial skimming",
     "SNF 10.62% > legal 8.75% → not adulterated by addition of water",
     "Final: one type of adulteration — partial skimming"
    ]
   }
  ]
 },
 {
  "key": "for",
  "num": 4,
  "name": "Formalin (formaldehyde)",
  "sub": "Chemical preservative",
  "use": "Detection of formalin in a given milk sample as a chemical preservative.",
  "procedure": [
   "5 ml milk + 5 ml distilled water, mix",
   "Add 2 drops of FeCl₃, mix",
   "Add few amounts of Gerber H₂SO₄ carefully down the tube wall",
   "Look for the ring between the two layers"
  ],
  "result": [
   "Violet ring between the two layers = contains formalin",
   "Yellow or orange ring between the two layers = does not contain formalin"
  ],
  "judge": [
   [
    "Normal milk must not contain formalin as a chemical preservative.",
    "But, my sample gives a violet ring between 2 layers (contains formalin).",
    "So, there is adulteration by addition of formalin → unfit for human consumption."
   ],
   [
    "Normal milk must not contain formalin as a chemical preservative.",
    "But, my sample gives a yellow or orange ring between 2 layers (does not contain formalin).",
    "So, there is no adulteration by addition of formalin → fit for human consumption."
   ]
  ],
  "note": "Disadvantages of chemical preservatives: poisonous and carcinogenic; interfere with the normal process of digestion; interfere with the ripening process of milk → products of inferior quality; promote carelessness and uncleanliness."
 },
 {
  "key": "sal",
  "num": 5,
  "name": "Salicylic acid",
  "sub": "Chemical preservative",
  "use": "Detection of salicylic acid in a given milk sample as a chemical preservative.",
  "procedure": [
   "5 ml milk in a test tube",
   "Add 2 drops of FeCl₃ (yellow)",
   "Mix"
  ],
  "result": [
   "Purple colour = contains salicylic acid",
   "No change in colour (yellow) = does not contain salicylic acid"
  ],
  "judge": [
   [
    "Normal milk must not contain salicylic acid as a chemical preservative.",
    "But, my sample gives a purple colour (contains salicylic acid).",
    "So, there is adulteration by addition of salicylic acid → unfit for human consumption."
   ],
   [
    "Normal milk must not contain salicylic acid as a chemical preservative.",
    "But, my sample gives no change in colour (yellow) (does not contain salicylic acid).",
    "So, there is no adulteration by addition of salicylic acid → fit for human consumption."
   ]
  ],
  "note": "The same disadvantages of chemical preservatives apply: poisonous and carcinogenic, interfere with digestion and with the ripening of milk, and promote carelessness and uncleanliness."
 },
 {
  "key": "bor",
  "num": 6,
  "name": "Boric acid / borax",
  "sub": "Glycerin test · chemical preservative",
  "use": "Detection of boric acid (borax) in a given milk sample as a chemical preservative.",
  "procedure": [
   "10 ml milk",
   "Add 2 drops of phenolphthalein (ph.ph)",
   "Add 4% NaOH drop by drop till a faint pink colour forms",
   "Add an equal amount of glycerin–water mixture"
  ],
  "result": [
   "Disappearance of the faint pink colour = contains boric acid",
   "Persistence of the faint pink colour = does not contain boric acid"
  ],
  "judge": [
   [
    "Normal milk must not contain boric acid as a chemical preservative.",
    "But, my sample gives disappearance of the faint pink colour (contains boric acid).",
    "So, there is adulteration by addition of boric acid → unfit for human consumption."
   ],
   [
    "Normal milk must not contain boric acid as a chemical preservative.",
    "But, my sample gives persistence of the faint pink colour (does not contain boric acid).",
    "So, there is no adulteration by addition of boric acid → fit for human consumption."
   ]
  ],
  "note": "Same disadvantages of chemical preservatives: poisonous and carcinogenic, interfere with digestion and with the ripening of milk, and promote carelessness and uncleanliness."
 },
 {
  "key": "h2o",
  "num": 7,
  "name": "Hydrogen peroxide",
  "sub": "Pen's test modified by Rushdy",
  "use": "Detection of hydrogen peroxide in a given milk sample as a chemical preservative (Pen's test modified by Rushdy).",
  "procedure": [
   "2 ml milk",
   "Add 2 ml of 1% HCl",
   "Add 2 ml of 10% KI",
   "Mix",
   "Add few drops of 0.5% hot potato starch"
  ],
  "result": [
   "Blue colour on the surface = positive (contains H₂O₂)",
   "No change in colour = negative (does not contain H₂O₂)"
  ],
  "judge": [
   [
    "Normal milk must not contain H₂O₂ as a chemical preservative.",
    "But, my sample gives a blue colour on the surface (contains H₂O₂).",
    "So, there is adulteration by addition of H₂O₂ → unfit for human consumption."
   ],
   [
    "Normal milk must not contain H₂O₂ as a chemical preservative.",
    "But, my sample gives no change in colour (does not contain H₂O₂).",
    "So, there is no adulteration by addition of H₂O₂ → fit for human consumption."
   ]
  ],
  "note": "Same disadvantages of chemical preservatives: poisonous and carcinogenic, interfere with digestion and with the ripening of milk, and promote carelessness and uncleanliness."
 },
 {
  "key": "tit",
  "num": 8,
  "name": "Titratable acidity",
  "sub": "Standard method · sanitary & keeping quality",
  "use": "Sanitary and keeping quality test; determine the titratable acidity of milk by the standard method.",
  "procedure": [
   "10 ml milk in a conical flask + a few drops of phenolphthalein",
   "Titrate with N/10 NaOH drop by drop with continuous swirling",
   "Stop at the first persistent faint pink colour",
   "Read the volume of NaOH used (R)"
  ],
  "result": [
   "A% = R/10 % lactic acid"
  ],
  "judge": [
   [
    "Legal A% of normal fresh milk is 0.12–0.16% (0.14%) L.A.",
    "But, my sample is ….. L.A%.",
    "So, my sample is soured → unfit for human consumption & heat treatment."
   ],
   [
    "Legal A% of normal fresh milk is 0.12–0.16% (0.14%) L.A.",
    "But, my sample is ….. L.A%.",
    "So, my sample is normal → fit for human consumption & heat treatment."
   ]
  ]
 },
 {
  "key": "apt",
  "num": 9,
  "name": "Alcohol precipitation (A.P.T.)",
  "sub": "Sanitary & keeping quality",
  "use": "Determine acid % in a milk sample and judge its sanitary and keeping quality.",
  "procedure": [
   "2 ml milk sample",
   "Add 2 ml of 68% ethyl alcohol",
   "Good mixing"
  ],
  "result": [
   "Fine precipitation adhering to the wall of the tube = positive",
   "No precipitation on the tube wall = negative"
  ],
  "judge": [
   [
    "Legal A% of fresh milk is lower than 0.21% L.A.",
    "But, my sample has reached 0.21% L.A.",
    "So, my sample is soured → unfit for human consumption & may be used in yoghurt processing."
   ],
   [
    "Legal A% of fresh milk is lower than 0.21% L.A.",
    "But, my sample hasn't reached 0.21% L.A.",
    "So, my sample is normal → fit for human consumption & heat treatment."
   ]
  ],
  "note": "Acidity of milk reaches 0.21% lactic acid in: mastitic milk caused by S. agalactiae, colostrum, and sweet curdling."
 },
 {
  "key": "cob",
  "num": 10,
  "name": "Clot on boiling (C.O.B.)",
  "sub": "Sanitary & keeping quality",
  "use": "Determine acid % in a milk sample and judge its sanitary and keeping quality.",
  "procedure": [
   "5 ml milk in a test tube",
   "Boil in a water bath"
  ],
  "result": [
   "Clot of milk in one mass = positive",
   "No clot particles = negative"
  ],
  "judge": [
   [
    "Legal A% of fresh milk is lower than 0.23% L.A.",
    "But, my sample has reached 0.23% L.A.",
    "So, my sample is soured → unfit for human consumption & heat treatment."
   ],
   [
    "Legal A% of fresh milk is lower than 0.23% L.A.",
    "But, my sample hasn't reached 0.23% L.A.",
    "So, my sample is normal → fit for human consumption & heat treatment."
   ]
  ]
 }
];
const EXAM = [
 {
  "q": "Detect the presence of formalin in the given milk sample.",
  "a": [
   "Take 5 ml milk + 5 ml distilled water, mix.",
   "Add 2 drops of FeCl₃, mix.",
   "Add few amounts of Gerber H₂SO₄ carefully down the tube wall.",
   "Violet ring between the two layers → contains formalin → adulterated, unfit for human consumption.",
   "Yellow or orange ring → does not contain formalin → fit for human consumption."
  ]
 },
 {
  "q": "Detect the presence of salicylic acid in the given milk sample.",
  "a": [
   "Take 5 ml milk in a test tube.",
   "Add 2 drops of FeCl₃ (yellow) and mix.",
   "Purple colour → contains salicylic acid → adulterated, unfit for human consumption.",
   "No change in colour (still yellow) → does not contain salicylic acid → fit for human consumption."
  ]
 },
 {
  "q": "Alcohol Precipitation Test (A.P.T.)",
  "a": [
   "2 ml milk + 2 ml of 68% ethyl alcohol, good mixing.",
   "Fine precipitation adhering to the wall of the tube → positive: acidity has reached 0.21% L.A. → soured, unfit for consumption, may be used in yoghurt processing.",
   "No precipitation on the tube wall → negative: acidity below 0.21% → normal, fit for consumption and heat treatment."
  ]
 },
 {
  "q": "Detect the presence of boric acid in the given milk sample.",
  "a": [
   "10 ml milk + 2 drops phenolphthalein.",
   "Add 4% NaOH drop by drop till a faint pink colour forms.",
   "Add an equal amount of glycerin–water mixture.",
   "Disappearance of the faint pink colour → contains boric acid → adulterated, unfit for human consumption.",
   "Persistence of the faint pink colour → does not contain boric acid → fit for human consumption."
  ]
 },
 {
  "q": "Clot on Boiling Test (C.O.B.)",
  "a": [
   "5 ml milk in a test tube, boil in a water bath.",
   "Clot of milk in one mass → positive: acidity has reached 0.23% L.A. → soured, unfit for consumption and heat treatment.",
   "No clot particles → negative: acidity below 0.23% → normal, fit for consumption and heat treatment."
  ]
 }
];
const EXAM_NOTE = "The sheet repeats “detect salicylic acid” on two pages; the two answers are the same, so it appears once here.";
