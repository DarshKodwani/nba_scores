from flask import Flask, render_template
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta

app = Flask(__name__)

team_logo_files = {
    "Hawks": "atlanta-hawks.png",
    "Celtics": "boston-celtics.png",
    "Nets": "brooklyn-nets.png",
    "Hornets": "charlotte-hornets.png",
    "Bulls": "chicago-bulls.png",
    "Cavaliers": "cleveland-cavaliers.png",
    "Mavericks": "dallas-mavericks.png",
    "Nuggets": "denver-nuggets.png",
    "Pistons": "detroit-pistons.png",
    "Warriors": "golden-state-warriors.png",
    "Rockets": "houston-rockets.png",
    "Pacers": "indiana-pacers.png",
    "Clippers": "los-angeles-clippers.png",
    "Lakers": "los-angeles-lakers.png",
    "Grizzlies": "memphis-grizzlies.png",
    "Heat": "miami-heat.png",
    "Bucks": "milwaukee-bucks.png",
    "Timberwolves": "minnesota-timberwolves.png",
    "Pelicans": "new-orleans-pelicans.png",
    "Knicks": "new-york-knicks.png",
    "Thunder": "oklahoma-city-thunder.png",
    "Magic": "orlando-magic.png",
    "76ers": "philadelphia-76ers.png",
    "Suns": "phoenix-suns.png",
    "Trail Blazers": "portland-trail-blazers.png",
    "Kings": "sacramento-kings.png",
    "Spurs": "san-antonio-spurs.png",
    "Raptors": "toronto-raptors.png",
    "Jazz": "utah-jazz.png",
    "Wizards": "washington-wizards.png"
}

def get_nba_scores():
    games = []
    # Scrape for today and yesterday
    for i in range(2):
        dt = datetime.now() - timedelta(days=i)
        month = dt.month
        day = dt.day
        year = dt.year
        url = f'https://www.basketball-reference.com/boxscores/?month={month}&day={day}&year={year}'
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'lxml')
            
            game_summaries = soup.find_all('div', class_='game_summary')
            
            for game in game_summaries:
                winner_team_element = game.find('tr', class_='winner')
                loser_team_element = game.find('tr', class_='loser')

                if winner_team_element and loser_team_element:
                    team1_name = loser_team_element.find('a').text
                    team1_score = int(loser_team_element.find('td', class_='right').text)
                    team1_status = 'losing'
                    team1_mascot = team1_name.split(' ')[-1]
                    if team1_name == 'Portland Trail Blazers':
                        team1_mascot = 'Trail Blazers'
                    team1_logo_file = team_logo_files.get(team1_mascot)
                    team1_logo = f'/static/logos/{team1_logo_file}' if team1_logo_file else None


                    team2_name = winner_team_element.find('a').text
                    team2_score = int(winner_team_element.find('td', class_='right').text)
                    team2_status = 'winning'
                    team2_mascot = team2_name.split(' ')[-1]
                    if team2_name == 'Portland Trail Blazers':
                        team2_mascot = 'Trail Blazers'
                    team2_logo_file = team_logo_files.get(team2_mascot)
                    team2_logo = f'/static/logos/{team2_logo_file}' if team2_logo_file else None

                    print(f"Team 1 Logo Path: {team1_logo}")
                    print(f"Team 2 Logo Path: {team2_logo}")

                    games.append({
                        'team1_name': team1_name,
                        'team1_score': team1_score,
                        'team1_status': team1_status,
                        'team1_logo': team1_logo,
                        'team2_name': team2_name,
                        'team2_score': team2_score,
                        'team2_status': team2_status,
                        'team2_logo': team2_logo,
                        'date': dt.strftime('%Y-%m-%d')
                    })
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data for {dt.strftime('%Y-%m-%d')}: {e}")
            return f"Error fetching data from basketball-reference.com: {e}"

    return games

@app.route('/')
def index():
    scores = get_nba_scores()
    if isinstance(scores, str):
        return render_template('index.html', error=scores)
    return render_template('index.html', scores=scores)

if __name__ == '__main__':
    app.run(debug=True, port=5001)