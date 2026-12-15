import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('reservas', '0003_alter_mesa_options_alter_reserva_options_and_more'),
    ]

    operations = [
        # Una mesa con reservas ya no puede borrarse (antes caía en cascada).
        # Las mesas fijas se siembran en poblar_bd.py, no aquí.
        migrations.AlterField(
            model_name='reserva',
            name='numero_mesa',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                related_name='reservas',
                to='reservas.mesa',
                verbose_name='Mesa',
            ),
        ),
    ]