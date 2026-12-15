import os

ENTRY = """A FACE (verbatim; swap A=new character): Ines Duarte,34,oval face,cheekbones,olive skin,freckled nose,wide-set almond brown eyes,low straight black brows,narrow nose,full lower lip,3mm mole 1cm under left outer eye,centre-part jaw-length black bob.
B STYLE/LIGHT (verbatim): Portra 400 35mm,grain,lifted blacks;soft 5500K key camera-left 45°,catchlight 10 o'clock,warm rim right;palette cream/rust/teal/charcoal.
USE A+B+[SCENE=rainy tram stop][POSE=shoulders 3/4,gaze lens,half-smile][WARDROBE=rust coat][CAMERA=85mm f/2.8,chest-up,eye-level,4:5]. Edit slots;approved render=face ref(high weight),fixed seed,CFG5.5.
NEGATIVE: lookalike,moved mole,beauty filter,plastic skin,extra fingers,flash,neon.
SCENES 1 Ines(mole/bob/wide eyes),rust coat,rainy tram stop. 2 Same Ines,cream apron,clay hands,pottery studio. 3 Same Ines,charcoal turtleneck,night train.
CHECK NO=reject,reroll seed only: mole? eyes/brows/lips? bob part/length? key left/catchlight10/rim right? 4 colours,grain/pores,5 fingers?"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
