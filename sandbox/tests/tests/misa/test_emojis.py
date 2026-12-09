from misa.emojis import EmojiFinder

def test_skin_tone():
    finder = EmojiFinder(implementation="emoji", include_skin_tone=True)
    text = "👍🏽"
    occurrences = finder.run(text)
    assert occurrences == {"👍🏽": ":pulgar_hacia_arriba_tono_de_piel_medio:"}
    
def test_without_skin_tone():
    finder = EmojiFinder(implementation="emoji", include_skin_tone=False)
    text = "👍🏽"
    occurrences = finder.run(text)
    assert occurrences == {"👍": ":pulgar_hacia_arriba:"}
