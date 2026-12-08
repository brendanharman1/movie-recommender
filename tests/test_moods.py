from src.moods import MOODS, list_moods


def test_moods_have_required_fields():
    for name, mood in MOODS.items():
        for key in ("anchor", "emoji", "max_runtime"):
            assert key in mood, f"{name} missing {key}"


def test_list_moods_matches_dict():
    assert list_moods() == list(MOODS.keys())


# TODO: once embed_moods works, test that mood_scores returns shape (n,)
# and that apply_runtime_penalty leaves short movies unchanged.
