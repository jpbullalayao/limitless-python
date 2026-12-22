# limitless-python

Python wrapper for the LimitlessTCG API

## Limitless? What is Limitless?

Limitless is an organization that provides competitive resources and information across Pokémon TCG, Pokémon VGC and other games.

For more information, check out the [Limitless](https://limitlesstcg.com/) home page.

## Installation

Below are some commands to install `limitless-python`, based on your project / environment:

```
$ uv add limitless-python

$ uv pip install limitless-python

$ pip3 install limitless-python
```

## Usage

```python
import limitless
limitless.api_token = "..."

# List all tournaments. List calls return a ListObject; items are in .data
tournaments = limitless.Tournament.list()
print(tournaments.data[0].id)

# List all games
games = limitless.Game.list()
print(games.data[0].id)

# Retrieve only VGC tournaments
# "VGC" game retrieved from game list via limitless.Game.list()
vgc_tournaments = limitless.Tournament.list(game="VGC")
print(vgc_tournaments.data[0].game)

# Retrieve details, standings, and pairings for a tournament
# ID retrieved from tournament list via limitless.Tournament.list().data[0].id
tournament_id = "64a347f1fa3294423e4e0d23"
details = limitless.Tournament.get_details(id=tournament_id)
print(details.organizer.name)

standings = limitless.Tournament.get_standings(id=tournament_id)
print(standings.data[0].player)
print(standings.data[0].record.wins)

pairings = limitless.Tournament.get_pairings(id=tournament_id)
print(pairings.data[0].player1)

# Retrieve deck categorization rules for a game. Requires an API key.
decks = limitless.Game.get_decks(id="PTCG")
print(decks.data[0].identifier)

# Response status is available on last_response
print(tournaments.last_response.code)
```

The list of API resources that are available via the `limitless` prefix are as follows:

```
Tournament
Game
TournamentStanding
TournamentPairing
DeckRule
ListObject
```

Find more usage documentation at our [wiki](https://github.com/jpbullalayao/limitless-python/wiki)

## Author's Note

Interested in the progress of this project? Follow & star the repo for live updates!

If you need to get a hold of me regarding this project, feel free to either:

- email me at professor.ragna@gmail.com
- tweet me [@professorragna](https://twitter.com/professorragna)
