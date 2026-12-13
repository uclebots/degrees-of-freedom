from misa.emojis import EmojiFinder, EmojiReplacer

def test_finder_with_skin_tone():
    finder = EmojiFinder(implementation="emoji", include_skin_tone=True)
    text = "👍🏽"
    occurrences = finder.run(text)
    assert occurrences == {"👍🏽": ":pulgar_hacia_arriba_tono_de_piel_medio:"}
    
def test_finder_without_skin_tone():
    finder = EmojiFinder(implementation="emoji", include_skin_tone=False)
    text = "👍🏽"
    occurrences = finder.run(text)
    assert occurrences == {"👍🏽": ":pulgar_hacia_arriba:"}

def test_replacer_with_skin_tone():
    replacer = EmojiReplacer(replacements_filename="emojis_skin_tone.csv", skin_tone=True)
    text = "👍🏽"
    result = replacer.run(text)
    assert result == "pulgar hacia arriba tono de piel medio"
    
def test_replacer_without_skin_tone():
    replacer = EmojiReplacer(replacements_filename="emojis.csv", skin_tone=False)
    text = "👍🏽"
    result = replacer.run(text)
    assert result == "pulgar hacia arriba"