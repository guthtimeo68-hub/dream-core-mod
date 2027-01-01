import os

def w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

w("src/main/java/com/dreamcore/mod/item/ModItems.java", """package com.dreamcore.mod.item;

import com.dreamcore.mod.DreamcoreMod;
import com.dreamcore.mod.block.ModBlocks;
import com.dreamcore.mod.entity.ModEntities;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.Vec3;
import net.minecraftforge.common.ForgeSpawnEggItem;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

public class ModItems {
    public static final DeferredRegister<Item> ITEMS = DeferredRegister.create(ForgeRegistries.ITEMS, DreamcoreMod.MOD_ID);

    private static void tp(ServerPlayer sp, ResourceKey<Level> key, Block floor) {
        ServerLevel t = sp.server.getLevel(key);
        if (t != null) {
            BlockPos d = new BlockPos(0, 100, 0);
            for (int x = -2; x <= 2; x++) for (int z = -2; z <= 2; z++) {
                t.setBlockAndUpdate(d.offset(x, -1, z), floor.defaultBlockState());
                t.setBlockAndUpdate(d.offset(x, 0, z), Blocks.AIR.defaultBlockState());
                t.setBlockAndUpdate(d.offset(x, 1, z), Blocks.AIR.defaultBlockState());
            }
            sp.teleportTo(t, 0.5, 100.0, 0.5, sp.getYRot(), sp.getXRot());
            t.playSound(null, d, SoundEvents.AMETHYST_BLOCK_CHIME, SoundSource.PLAYERS, 1.0f, 1.0f);
        }
    }

    public static final RegistryObject<Item> STARLIGHT_PILLOW = ITEMS.register("starlight_pillow", () -> new Item(new Item.Properties().stacksTo(1)) {
        @Override public InteractionResultHolder<ItemStack> use(Level l, Player p, InteractionHand h) {
            if (!l.isClientSide && p instanceof ServerPlayer sp) { tp(sp, l.dimension() == DreamcoreMod.PASTEL_MEADOW ? Level.OVERWORLD : DreamcoreMod.PASTEL_MEADOW, ModBlocks.VIVID_GRASS.get()); p.getCooldowns().addCooldown(this, 40); }
            return InteractionResultHolder.sidedSuccess(p.getItemInHand(h), l.isClientSide);
        }
    });

    public static final RegistryObject<Item> LIMINAL_KEY = ITEMS.register("liminal_key", () -> new Item(new Item.Properties().stacksTo(1)) {
        @Override public InteractionResultHolder<ItemStack> use(Level l, Player p, InteractionHand h) {
            if (!l.isClientSide && p instanceof ServerPlayer sp) { tp(sp, l.dimension() == DreamcoreMod.POOLROOMS ? DreamcoreMod.YELLOW_HALLS : DreamcoreMod.POOLROOMS, ModBlocks.POOL_TILE_BLUE.get()); p.getCooldowns().addCooldown(this, 40); }
            return InteractionResultHolder.sidedSuccess(p.getItemInHand(h), l.isClientSide);
        }
    });

    public static final RegistryObject<Item> ARCADE_TICKET = ITEMS.register("arcade_ticket", () -> new Item(new Item.Properties().stacksTo(16)) {
        @Override public InteractionResultHolder<ItemStack> use(Level l, Player p, InteractionHand h) {
            if (!l.isClientSide && p instanceof ServerPlayer sp) { tp(sp, DreamcoreMod.ENDLESS_PLAYGROUND, ModBlocks.PLAY_PLASTIC_RED.get()); p.getCooldowns().addCooldown(this, 40); }
            return InteractionResultHolder.sidedSuccess(p.getItemInHand(h), l.isClientSide);
        }
    });

    public static final RegistryObject<Item> ROTARY_PHONE = ITEMS.register("rotary_phone", () -> new Item(new Item.Properties().stacksTo(1)) {
        @Override public InteractionResultHolder<ItemStack> use(Level l, Player p, InteractionHand h) {
            if (!l.isClientSide && p instanceof ServerPlayer sp) { tp(sp, Level.OVERWORLD, Blocks.GRASS_BLOCK); p.getCooldowns().addCooldown(this, 40); }
            return InteractionResultHolder.sidedSuccess(p.getItemInHand(h), l.isClientSide);
        }
    });

    public static final RegistryObject<Item> CRACKED_MIRROR = ITEMS.register("cracked_mirror", () -> new Item(new Item.Properties().stacksTo(1)) {
        @Override public InteractionResultHolder<ItemStack> use(Level l, Player p, InteractionHand h) {
            if (!l.isClientSide) { Vec3 v = p.getLookAngle().scale(8.0); p.teleportTo(p.getX() + v.x, p.getY() + 0.5, p.getZ() + v.z); l.playSound(null, p.blockPosition(), SoundEvents.GLASS_BREAK, SoundSource.PLAYERS, 0.7f, 1.5f); p.getCooldowns().addCooldown(this, 30); }
            return InteractionResultHolder.sidedSuccess(p.getItemInHand(h), l.isClientSide);
        }
    });

    public static final RegistryObject<Item> VHS_CAMCORDER = ITEMS.register("vhs_camcorder", () -> new Item(new Item.Properties().stacksTo(1)) {
        @Override public void inventoryTick(ItemStack s, Level l, Entity e, int slot, boolean sel) {
            if (!l.isClientSide && sel && e instanceof Player p) { p.addEffect(new MobEffectInstance(MobEffects.NIGHT_VISION, 220, 0, false, false)); p.displayClientMessage(Component.literal("\\u00a7c\\u25cf REC \\u00a7f[1998-07-14]"), true); }
        }
    });

    public static final RegistryObject<Item> PORTABLE_NEON = ITEMS.register("portable_neon", () -> new Item(new Item.Properties().stacksTo(1)) {
        @Override public void inventoryTick(ItemStack s, Level l, Entity e, int slot, boolean sel) {
            if (!l.isClientSide && sel && e instanceof Player p) p.addEffect(new MobEffectInstance(MobEffects.GLOWING, 40, 0, false, false));
        }
    });

    public static final RegistryObject<Item> GUMMY_STAR = ITEMS.register("gummy_star", () -> new Item(new Item.Properties().food(new FoodProperties.Builder().nutrition(4).saturationMod(0.6f).alwaysEat().effect(() -> new MobEffectInstance(MobEffects.LEVITATION, 80, 0), 0.5f).effect(() -> new MobEffectInstance(MobEffects.MOVEMENT_SPEED, 200, 1), 0.5f).build())));
    public static final RegistryObject<Item> PASTEL_JUICE_BOX = ITEMS.register("pastel_juice_box", () -> new Item(new Item.Properties().food(new FoodProperties.Builder().nutrition(6).saturationMod(0.8f).alwaysEat().effect(() -> new MobEffectInstance(MobEffects.REGENERATION, 160, 1), 1.0f).build())));

    public static final RegistryObject<Item> WATCHER_EGG = ITEMS.register("the_watcher_spawn_egg", () -> new ForgeSpawnEggItem(ModEntities.THE_WATCHER, 0x111118, 0xFFFFFF, new Item.Properties()));
    public static final RegistryObject<Item> JELLY_EGG = ITEMS.register("cloud_jelly_spawn_egg", () -> new ForgeSpawnEggItem(ModEntities.CLOUD_JELLY, 0xFFB6C1, 0xE0FFFF, new Item.Properties()));
    public static final RegistryObject<Item> MANNEQUIN_EGG = ITEMS.register("faceless_mannequin_spawn_egg", () -> new ForgeSpawnEggItem(ModEntities.FACELESS_MANNEQUIN, 0xF5F5F5, 0xD0C0A0, new Item.Properties()));
    public static final RegistryObject<Item> STALKER_EGG = ITEMS.register("static_stalker_spawn_egg", () -> new ForgeSpawnEggItem(ModEntities.STATIC_STALKER, 0x222222, 0xCCCCCC, new Item.Properties()));
    public static final RegistryObject<Item> BALLOON_EGG = ITEMS.register("smiley_balloon_spawn_egg", () -> new ForgeSpawnEggItem(ModEntities.SMILEY_BALLOON, 0xFFE600, 0x111111, new Item.Properties()));
}
""")

print("ETAPE 3 TERMINEE : Les 9 items et 5 oeufs sont crees !")
