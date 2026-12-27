from misa.emojis import EmojiFinder, EmojiReplacer, EmojiOccurrence
from emoji import analyze

def test_emoji_analyze():
    # This test only documents emoji.analyze behavior, it does not test our code directly.
    text = "Hello😊!"
    occurrences = list(analyze(text))
    
    assert (occurrences[0].chars, occurrences[0].value.start, occurrences[0].value.end) == ("😊", 5, 6)

def test_finder_emoji():
    finder = EmojiFinder(implementation="emoji", include_skin_tone=False)
    text = "Hello😊!"
    occurrences = finder.run(text)
    assert occurrences == [EmojiOccurrence(chars="😊", start=5, end=6, desc={'en': ':smiling_face_with_smiling_eyes:', 'status': 2, 'E': 0.6, 'alias': [':blush:'], 'es': ':cara_feliz_con_ojos_sonrientes:'})]

def test_finder_demoji():
    finder = EmojiFinder(implementation="demoji", include_skin_tone=False)
    text = "Hello😊!"
    occurrences = finder.run(text)
    assert occurrences == [EmojiOccurrence(chars="😊", start=5, end=6, desc="")]
    
def test_finder_with_skin_tone():
    finder = EmojiFinder(implementation="emoji", include_skin_tone=True)
    text = "👍🏽"
    occurrences = finder.run(text)
    assert occurrences == [EmojiOccurrence(chars="👍🏽", start=0, end=2, desc={'en': ':thumbs_up_medium_skin_tone:', 'status': 2, 'E': 1, 'es': ':pulgar_hacia_arriba_tono_de_piel_medio:'})]
    
def test_finder_without_skin_tone():
    finder = EmojiFinder(implementation="emoji", include_skin_tone=False)
    text = "👍🏽"
    occurrences = finder.run(text)
    assert occurrences == [EmojiOccurrence(chars="👍🏽", start=0, end=2, desc={'en': ':thumbs_up_medium_skin_tone:', 'status': 2, 'E': 1, 'es': ':pulgar_hacia_arriba_tono_de_piel_medio:'})]

def test_replacer_with_skin_tone():
    replacer = EmojiReplacer(skin_tone=True)
    text = "👍🏽"
    result = replacer.run(text)
    assert result == "pulgar hacia arriba tono de piel medio"
    
def test_replacer_without_skin_tone():
    replacer = EmojiReplacer(skin_tone=False)
    text = "👍🏽"
    result = replacer.run(text)
    assert result == "pulgar hacia arriba"
    
def test_replacer_without_spaces_before():
    replacer = EmojiReplacer(skin_tone=False)
    text = "Hola👍🏽"
    result = replacer.run(text)
    assert result == "Hola pulgar hacia arriba"
    
def test_replacer_without_spaces_after():
    replacer = EmojiReplacer(skin_tone=False)
    text = "👍🏽Hola"
    result = replacer.run(text)
    assert result == "pulgar hacia arriba Hola"