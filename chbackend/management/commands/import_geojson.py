
import json
from datetime import datetime
from pathlib import Path

from django.contrib.gis.geos import Point
from django.core.management.base import BaseCommand
from django.db import transaction


from chbackend.models import Place, Category


class Command(BaseCommand):
    help = "Import places from GeoJSON file"

    def add_arguments(self, parser):
        parser.add_argument("file_path", type=str)

    @transaction.atomic
    def handle(self, *args, **options):
        file_path = Path(options["file_path"])

        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        created_count = 0
        updated_count = 0

        for feature in data["features"]:
            properties = feature["properties"]
            geometry = feature["geometry"]

            if geometry["type"] != "Point":
                continue

            longitude, latitude = geometry["coordinates"]
            category_obj, _ = Category.objects.get_or_create(category_name=properties["category"])

            place, created = Place.objects.update_or_create(
                id=properties["id"],
                defaults={
                    "place_name": properties["place_name"],
                    "category": category_obj,
                    "description": properties.get("description", ""),
                    "point_geom": Point(
                        longitude,
                        latitude,
                        srid=4326
                    ),
                    "active": properties.get("active", True),
                    "created_at": datetime.fromisoformat(
                        properties["created_at"].replace("Z", "+00:00")
                    ),
                    "updated_at": datetime.fromisoformat(
                        properties["updated_at"].replace("Z", "+00:00")
                    ),
                }
            )

            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Import completed: "
                f"{created_count} created, "
                f"{updated_count} updated"
            )
        )
