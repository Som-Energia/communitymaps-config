import odooly
from configparser import ConfigParser
import csv
from slugify import slugify
import base64

config = ConfigParser()
config.read('odooly.ini')
client = odooly.Client.from_config('local')


map = client.env['cm.map'].search([('slug_id', '=', 'eie')])[0]
presenter = client.env['cm.presenter.model'].search([('name', '=', 'EiE')])[0]

def _prepare_creation_params(row):
    creation_params = {
        'type': 'place',
        'status': 'published',
        'name': row[0],
        'slug_id': _generate_slug(row[0]),
        'address_txt': row[1],
        'map_id': map.id,
        'interaction_method': 'external_link',
        'presenter_model_id': presenter.id

    }
    coord_split = row[2].split(",")
    if len(coord_split) == 2:
        creation_params['lat'] = _sanitize_coord(coord_split[0])
        creation_params['lng'] = _sanitize_coord(coord_split[1])
    else:
        print("PROBLEM ON COORDS: {}".format(row[0]))

    # category
    if row[6]:
        category = client.env['cm.place.category'].search([('slug_id', '=', row[6].strip())])
        if category:
            creation_params["place_category_id"] = category[0].id
        else:
            print("NO CATEGORY FOR: {}".format(row[0]))

    # external link
    external_link_data = []
    if row[5]:
        creation_params['social_shareable_url'] = row[5]
        external_link_data.append((0,0,{
            "name": "Visita la web",
            "url": row[5],
            "target": "_blank",
            "button_color_config_id": 1, #Careful with fixed DB ids!!!
        }))
    if external_link_data:
        creation_params['external_link_ids'] = external_link_data

    return creation_params

def _sanitize_coord(coord):
    # if coord.count(".") > 1:
    #     coord_arr = coord.split(".")
    #     return coord_arr[0]+"."+coord_arr[1]+coord_arr[2]+coord_arr[3]
    return coord.strip()

def _generate_slug(name):
    if name:
        original_slug = slugify(name)
        proposed_slug = original_slug
        unique = _is_slug_unique(proposed_slug)
        i = 1
        while unique is False:
            proposed_slug = original_slug + "-" + str(i)
            unique = _is_slug_unique(proposed_slug)
            i += 1
        return proposed_slug
    return ""

def _is_slug_unique(slug=False):
    search_query = [("slug_id", "=", slug)]
    existing_model = client.env['cm.place'].search(search_query)
    if existing_model:
        return False
    return True

def _setup_place_meta_description(place, row):
    if row[4]:
        meta_description = "<p class='font-bold text-center text-sm'>{}</p>".format(row[4])
        place_meta_description = client.env['cm.place.presenter.metadata'].search([
            ('place_id', '=', place.id),
            ('key', '=', 'eie_description'),
        ], limit=1)
        if place_meta_description:
            place_meta_description.write({
                "value": meta_description
            })
        else:
            place_meta_description = client.env['cm.place.presenter.metadata'].create({
                "place_id": place.id,
                "key": "pgm_description",
                "value": meta_description
            })
    return True

def _setup_place_image(place, row):
    # image
    if row[7]:
        try:
            img_path = 'eie-images/{}'.format(row[7])
            with open(img_path, 'rb') as f:
                img_base64 = base64.b64encode(f.read()).decode('utf-8')
            client.env['cm.place.image'].create({
                "place_id": place.id,
                "image_1920": img_base64
            })
        except Exception as e:
            print("PROBLEM PROCESSING IMAGE FOR: {}".format(row[0]))
            return False
        return True
    return False


with open('eie-places.csv') as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=';')
    line_count = 0
    for row in csv_reader:
        print("Creation params for {}".format(row[0]))
        place_params = _prepare_creation_params(row)
        if place_params:
            place = client.env['cm.place'].create(place_params)
            place.build_presenter_metadata_ids()
            _setup_place_meta_description(place, row)
            _setup_place_image(place,row)
            line_count += 1
            # TODO: Once we got final text we need to enable this transation
            # for link in place.external_link_ids:
            #     if link.name == "Más información":
            #         link.with_context(lang='ca_ES').write({"name":"Més informació"})
            #         link.with_context(lang='eu_ES').write({"name":"Informazio gehiago"})
    print(f'Processed {line_count} lines.')
