from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config
from models import db, User

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    # Sitio informativo (sitio 1)
    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/about')
    def about():
        return render_template('about.html')

    # Sitio CRUD usuarios (sitio 2)
    @app.route('/users')
    def users_list():
        users = User.query.all()
        return render_template('users_list.html', users=users)

    @app.route('/users/new', methods=['GET', 'POST'])
    def user_new():
        if request.method == 'POST':
            nombre = request.form['nombre'].strip()
            email = request.form['email'].strip()
            telefono = request.form.get('telefono', '').strip()
            if not nombre or not email:
                flash('Nombre y email son obligatorios', 'danger')
                return redirect(url_for('user_new'))
            # chequeo simple de email duplicado
            if User.query.filter_by(email=email).first():
                flash('El email ya está registrado', 'warning')
                return redirect(url_for('user_new'))

            user = User(nombre=nombre, email=email, telefono=telefono)
            db.session.add(user)
            db.session.commit()
            flash('Usuario creado con éxito', 'success')
            return redirect(url_for('users_list'))
        return render_template('user_form.html', user=None)

    @app.route('/users/edit/<int:user_id>', methods=['GET', 'POST'])
    def user_edit(user_id):
        user = User.query.get_or_404(user_id)
        if request.method == 'POST':
            user.nombre = request.form['nombre'].strip()
            user.email = request.form['email'].strip()
            user.telefono = request.form.get('telefono', '').strip()
            db.session.commit()
            flash('Usuario actualizado', 'success')
            return redirect(url_for('users_list'))
        return render_template('user_form.html', user=user)

    @app.route('/users/delete/<int:user_id>', methods=['POST'])
    def user_delete(user_id):
        user = User.query.get_or_404(user_id)
        db.session.delete(user)
        db.session.commit()
        flash('Usuario eliminado', 'success')
        return redirect(url_for('users_list'))

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=8000)

