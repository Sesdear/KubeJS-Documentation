# Effects, potions, attributes, tabs and other registries

`startup_scripts` can register more than items and blocks through `StartupEvents.registry(<registry>, ...)`. All of these need a game restart; check registration errors in `logs/kubejs/startup.log`.

| Registry (`registry`) | Builder | Purpose |
| --- | --- | --- |
| `mob_effect` | `MobEffectBuilder` | custom effect: colour, category, tick, attributes |
| `potion` | `PotionBuilder` | potion from effects (`addEffect`) |
| `attribute` | `AttributeBuilder` | attribute (`sentiment`, range, default) |
| `sound_event` | `SoundEventBuilder` | sound event (`sound(...)`, `subtitle`) |
| `particle_type` | `ParticleTypeBuilder` | particle type (texture, `overrideLimiter`; `codec`/`streamCodec` are technical) |
| `creative_mode_tab` | `CreativeTabBuilder` | creative tab (`displayName`, `icon`, `content`) |
| `painting_variant` | `PaintingVariantBuilder` | painting variant (`size`, `assetId`) |
| `jukebox_song` | `JukeboxSongBuilder` | jukebox song (`song`, `description`, `comparatorOutput`) |
| `custom_stat` | `CustomStatBuilder` | custom statistic (`displayName`) |
| `point_of_interest_type` | `PoiTypeBuilder` | POI for professions (`block`, `maxTickets`, `validRange`; registry name is exactly `point_of_interest_type`) |
| `villager_type` | `VillagerTypeBuilder` | villager type |
| `villager_profession` | `VillagerProfessionBuilder` | profession (`poiType`, `requestedItems`, `secondaryPoi`, `workSound`) |
| `armor_material` | `ArmorMaterialBuilder` | armor material (`defense`, `enchantmentValue`, `equipSound`, `repairIngredient`, `toughness`, `knockbackResistance`) |
| `neoforge:fluid_type` | `FluidTypeBuilder` | standalone fluid type |

## Effects, potions and attributes

{{ example:EX-START-08 }}

## Sounds, particles, paintings, music, stats, POI and villagers

{{ example:EX-START-09 }}

## Creative tabs

{{ example:EX-START-10 }}

## Client registrations at startup

{{ example:EX-START-11 }}

## Builder tour

Full method list and signatures: [`EX-TOUR-BUILDERS`](../reference/examples.md#EX-TOUR-BUILDERS), [Fluid and misc builders](../reference/builders-fluids-misc.md).

## Next

[Events: blocks, items, players and world](events.md).
