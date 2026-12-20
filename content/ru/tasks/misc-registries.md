# Эффекты, зелья, атрибуты, вкладки и прочие регистрации

В `startup_scripts` через `StartupEvents.registry(<registry>, ...)` регистрируются не только предметы и блоки. Ниже — остальные типы объектов. Все они требуют перезапуска игры; ошибки регистрации смотрите в `logs/kubejs/startup.log`.

| Реестр (`registry`) | Билдер | Назначение |
| --- | --- | --- |
| `mob_effect` | `MobEffectBuilder` | свой эффект: цвет, категория, тик, атрибуты |
| `potion` | `PotionBuilder` | зелье из эффектов (`addEffect`) |
| `attribute` | `AttributeBuilder` | атрибут (`sentiment`, диапазон, значение по умолчанию) |
| `sound_event` | `SoundEventBuilder` | звуковое событие (`sound(...)`, `subtitle`) |
| `particle_type` | `ParticleTypeBuilder` | тип частицы (текстура, `overrideLimiter`; `codec`/`streamCodec` — технические) |
| `creative_mode_tab` | `CreativeTabBuilder` | вкладка creative (`displayName`, `icon`, `content`) |
| `painting_variant` | `PaintingVariantBuilder` | вариант картины (`size`, `assetId`) |
| `jukebox_song` | `JukeboxSongBuilder` | песня для пластинки (`song`, `description`, `comparatorOutput`) |
| `custom_stat` | `CustomStatBuilder` | своя статистика (`displayName`) |
| `point_of_interest_type` | `PoiTypeBuilder` | POI для профессий (`block`, `maxTickets`, `validRange`; имя реестра именно `point_of_interest_type`) |
| `villager_type` | `VillagerTypeBuilder` | тип жителя |
| `villager_profession` | `VillagerProfessionBuilder` | профессия (`poiType`, `requestedItems`, `secondaryPoi`, `workSound`) |
| `armor_material` | `ArmorMaterialBuilder` | материал брони (`defense`, `enchantmentValue`, `equipSound`, `repairIngredient`, `toughness`, `knockbackResistance`) |
| `neoforge:fluid_type` | `FluidTypeBuilder` | отдельный тип жидкости |

## Эффекты, зелья и атрибуты

{{ example:EX-START-08 }}

## Звуки, частицы, картины, музыка, статистика, POI и жители

{{ example:EX-START-09 }}

## Вкладки creative

{{ example:EX-START-10 }}

## Клиентские регистрации на startup

{{ example:EX-START-11 }}

## Тур по всем билдерам

Полный список методов и сигнатур: [`EX-TOUR-BUILDERS`](../reference/examples.md#EX-TOUR-BUILDERS), [Билдеры жидкостей и прочих объектов](../reference/builders-fluids-misc.md).

## Дальше

[События: блоки, предметы, игроки и мир](events.md).
