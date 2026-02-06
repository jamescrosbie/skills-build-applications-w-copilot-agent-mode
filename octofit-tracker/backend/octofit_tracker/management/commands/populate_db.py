from django.core.management.base import BaseCommand
from django.db import connection

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        # Delete existing collections
        with connection.cursor() as cursor:
            cursor.execute('DROP COLLECTION IF EXISTS users')
            cursor.execute('DROP COLLECTION IF EXISTS teams')
            cursor.execute('DROP COLLECTION IF EXISTS activities')
            cursor.execute('DROP COLLECTION IF EXISTS leaderboard')
            cursor.execute('DROP COLLECTION IF EXISTS workouts')

        # Insert test data
        with connection.cursor() as cursor:
            # Users
            users = [
                {'name': 'Iron Man', 'email': 'ironman@marvel.com', 'team': 'marvel'},
                {'name': 'Captain America', 'email': 'cap@marvel.com', 'team': 'marvel'},
                {'name': 'Wonder Woman', 'email': 'wonderwoman@dc.com', 'team': 'dc'},
                {'name': 'Batman', 'email': 'batman@dc.com', 'team': 'dc'},
            ]
            for user in users:
                cursor.execute('INSERT INTO users (name, email, team) VALUES (%s, %s, %s)', [user['name'], user['email'], user['team']])

            # Unique index on email
            cursor.execute('CREATE INDEX email_unique ON users (email) UNIQUE')

            # Teams
            teams = [
                {'name': 'marvel', 'members': ['Iron Man', 'Captain America']},
                {'name': 'dc', 'members': ['Wonder Woman', 'Batman']},
            ]
            for team in teams:
                cursor.execute('INSERT INTO teams (name, members) VALUES (%s, %s)', [team['name'], str(team['members'])])

            # Activities
            activities = [
                {'user': 'Iron Man', 'activity': 'Running', 'duration': 30},
                {'user': 'Wonder Woman', 'activity': 'Cycling', 'duration': 45},
            ]
            for activity in activities:
                cursor.execute('INSERT INTO activities (user, activity, duration) VALUES (%s, %s, %s)', [activity['user'], activity['activity'], activity['duration']])

            # Leaderboard
            leaderboard = [
                {'team': 'marvel', 'points': 100},
                {'team': 'dc', 'points': 90},
            ]
            for entry in leaderboard:
                cursor.execute('INSERT INTO leaderboard (team, points) VALUES (%s, %s)', [entry['team'], entry['points']])

            # Workouts
            workouts = [
                {'user': 'Iron Man', 'workout': 'Pushups', 'reps': 50},
                {'user': 'Batman', 'workout': 'Situps', 'reps': 40},
            ]
            for workout in workouts:
                cursor.execute('INSERT INTO workouts (user, workout, reps) VALUES (%s, %s, %s)', [workout['user'], workout['workout'], workout['reps']])

        self.stdout.write(self.style.SUCCESS('octofit_db database populated with test data.'))
