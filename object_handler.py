from sprite_object import *
from npc import *

class ObjectHandler:
    def __init__(self, game):
        self.game = game
        self.sprite_list = []
        self.npc_list = []
        self.npc_sprite_path = 'resources/sprites/npc/'
        self.static_sprite_path = 'resources/sprites/static_sprites/'
        self.anim_sprite_path = 'resources/sprites/animated_sprites/'
        add_sprite = self.add_sprite
        add_npc = self.add_npc
        self.npc_positions = {}

        # Sprite map
        add_sprite(SpriteObject(game))
        add_sprite(AnimatedSprite(game, pos=(1.5, 1.5)))
        add_sprite(AnimatedSprite(game, pos=(1.5, 7.5)))
        add_sprite(AnimatedSprite(game, pos=(5.5, 3.25)))
        add_sprite(AnimatedSprite(game, pos=(5.5, 4.75)))
        add_sprite(AnimatedSprite(game, pos=(7.5, 2.5)))
        add_sprite(AnimatedSprite(game, pos=(7.5, 5.5)))

        # NPC map
        positions = [(7.5, 2.5), (8.0, 4.0), (8.5, 5.5), (9.5, 3.0), (10.0, 1.5), (10.5, 4.5), (9.5, 2.5), (9.5, 5.0),
                     (10.5, 5.0), (8.5, 5.0), (7.5, 4.8), (8.0, 5.0), (10.0, 5.2)]
        npc_classes = [CrabNPC, Succinct_CharNPC, WarriorNPC, PwoofNPC]
        for pos in positions:
            npc_class = choice(npc_classes)
            add_npc(npc_class(game, pos=pos))

    def update(self):
        self.npc_positions = {npc.map_pos for npc in self.npc_list if npc.alive}
        [sprite.update() for sprite in self.sprite_list]
        [npc.update() for npc in self.npc_list]

    def add_npc(self, npc):
        self.npc_list.append(npc)

    def add_sprite(self, sprite):
        self.sprite_list.append(sprite)