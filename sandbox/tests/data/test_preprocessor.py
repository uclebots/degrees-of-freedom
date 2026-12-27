from misa.preprocess import Preprocessor

def test_comment_with_multiple_emojis():
    comment = '@usuario Y USTEDES ,AGRANDANDO LA GRIETA  ,CON SUS COMENTARIOS "A PROPÓSITO "\n\nYA NO PARECEN ,\nSON C5N \n@usuario \n@usuario \n@usuario \n@usuario \n✌🏿🧑🏿💰✌🏿👩🏿💰✌🏿🧑🏿💰✌🏿👩🏿💰💰💰💰💰💰💰💰💰💰💰'
    assert Preprocessor().run(comment) == "usted agrand griet comentari `` proposit `` no parec c5n man señal victori person adult bols diner man señal victori muj bols diner man señal victori person adult bols diner man señal victori muj bols diner bols diner bols diner bols diner bols diner bols diner bols diner bols diner bols diner bols diner bols diner"