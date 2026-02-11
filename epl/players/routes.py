from flask import Blueprint, render_template, redirect, url_for, request, flash
from epl.extensions import db
from epl.models import Club, Player

player_bp = Blueprint('players', __name__, template_folder='templates')



@player_bp.route('/')
def index():
    players = db.session.scalars(db.select(Player)).all()
    return render_template(
        'players/index.html',
        title='Players Page',
        players=players
    )

@player_bp.route('/new', methods=['GET', 'POST'])
def new_player():
    clubs = db.session.scalars(db.select(Club)).all()

    if request.method == 'POST':
        name = request.form['name']
        position = request.form['position']
        nationality = request.form['nationality']
        goals = int(request.form['goals'])
        squad_no = int(request.form['squad_no'])
        img = request.form['img']
        club_id = int(request.form['club_id'])

        
        if position == "Goalkeeper":
            clean_sheets = request.form.get('clean_sheets')
            clean_sheets = int(clean_sheets) if clean_sheets else 0
        else:
            clean_sheets = None

        player = Player(
            name=name,
            position=position,
            nationality=nationality,
            goals=goals,
            squad_no=squad_no,
            img=img,
            club_id=club_id,
            clean_sheets=clean_sheets
        )

        db.session.add(player)
        db.session.commit()
        flash('Add new player successfully', 'success')
        return redirect(url_for('players.index'))

    return render_template(
        'players/new_player.html',
        title='New Player Page',
        clubs=clubs
    )



@player_bp.route('/search', methods=['POST'])
def search_player():
    player_name = request.form['player_name']
    players = db.session.scalars(
        db.select(Player).where(Player.name.like(f'%{player_name}%'))
    ).all()

    return render_template(
        'players/search_player.html',
        title='Search Player Page',
        players=players
    )



@player_bp.route('/<int:id>/info')
def info_player(id):
    player = db.session.get(Player, id)
    return render_template(
        'players/info_player.html',
        title='Info Player Page',
        player=player
    )



@player_bp.route('/<int:id>/update', methods=['GET', 'POST'])
def update_player(id):
    player = db.session.get(Player, id)
    clubs = db.session.scalars(db.select(Club)).all()

    if request.method == 'POST':
        player.name = request.form['name']
        player.position = request.form['position']
        player.nationality = request.form['nationality']
        player.goals = int(request.form['goals'])
        player.squad_no = int(request.form['squad_no'])
        player.img = request.form['img']
        player.club_id = int(request.form['club_id'])

        
        if player.position == "Goalkeeper":
            clean_sheets = request.form.get('clean_sheets')
            player.clean_sheets = int(clean_sheets) if clean_sheets else 0
        else:
            player.clean_sheets = None

        db.session.commit()
        flash('Update player successfully', 'success')
        return redirect(url_for('players.index'))

    return render_template(
        'players/update_player.html',
        title='Update Player Page',
        player=player,
        clubs=clubs
    )
