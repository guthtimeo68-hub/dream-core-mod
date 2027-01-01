import os

def w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

w("src/main/java/com/dreamcore/mod/block/ModBlocks.java", """package com.dreamcore.mod.block;

import com.dreamcore.mod.DreamcoreMod;
import com.dreamcore.mod.item.ModItems;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;
import java.util.function.Supplier;

public class ModBlocks {
    public static final DeferredRegister<Block> BLOCKS = DeferredRegister.create(ForgeRegistries.BLOCKS, DreamcoreMod.MOD_ID);

    public static final RegistryObject<Block> VIVID_GRASS = reg("vivid_grass", () -> new Block(BlockBehaviour.Properties.of().strength(0.6f).sound(SoundType.GRASS)));
    public static final RegistryObject<Block> POOL_TILE_WHITE = reg("pool_tile_white", () -> new Block(BlockBehaviour.Properties.of().strength(1.5f).sound(SoundType.GLASS)));
    public static final RegistryObject<Block> POOL_TILE_BLUE = reg("pool_tile_blue", () -> new Block(BlockBehaviour.Properties.of().strength(1.5f).sound(SoundType.GLASS)));
    public static final RegistryObject<Block> DAMP_CARPET = reg("damp_carpet", () -> new Block(BlockBehaviour.Properties.of().strength(0.5f).sound(SoundType.WOOL)));
    public static final RegistryObject<Block> YELLOW_WALLPAPER = reg("yellow_wallpaper", () -> new Block(BlockBehaviour.Properties.of().strength(1.0f).sound(SoundType.WOOD)));
    public static final RegistryObject<Block> PLAY_PLASTIC_RED = reg("play_plastic_red", () -> new Block(BlockBehaviour.Properties.of().strength(1.0f).sound(SoundType.WOOD)));
    public static final RegistryObject<Block> PLAY_PLASTIC_BLUE = reg("play_plastic_blue", () -> new Block(BlockBehaviour.Properties.of().strength(1.0f).sound(SoundType.WOOD)));
    public static final RegistryObject<Block> NEON_HUM_BLOCK = reg("neon_hum_block", () -> new Block(BlockBehaviour.Properties.of().strength(0.5f).sound(SoundType.GLASS).lightLevel(s -> 15)));
    public static final RegistryObject<Block> MISSING_CHECKER_BLOCK = reg("missing_checker_block", () -> new Block(BlockBehaviour.Properties.of().strength(2.0f).sound(SoundType.STONE)));

    public static final RegistryObject<Block> BALL_PIT_BLOCK = reg("ball_pit_block", () -> new Block(BlockBehaviour.Properties.of().strength(0.4f).sound(SoundType.WOOL)) {
        @Override public void fallOn(Level l, BlockState s, BlockPos p, Entity e, float d) { e.causeFallDamage(d, 0.0f, l.damageSources().fall()); }
    });

    public static final RegistryObject<Block> CRT_TV = reg("crt_tv", () -> new Block(BlockBehaviour.Properties.of().strength(1.0f).sound(SoundType.METAL).lightLevel(s -> 12)) {
        @Override public InteractionResult use(BlockState s, Level l, BlockPos p, Player pl, InteractionHand h, BlockHitResult hit) {
            if (!l.isClientSide && pl instanceof ServerPlayer sp) {
                var key = l.dimension() == DreamcoreMod.BLUE_SCREEN ? DreamcoreMod.PASTEL_MEADOW : DreamcoreMod.BLUE_SCREEN;
                ServerLevel target = sp.server.getLevel(key);
                if (target != null) {
                    BlockPos d = new BlockPos(0, 100, 0);
                    for (int x = -2; x <= 2; x++) for (int z = -2; z <= 2; z++) target.setBlockAndUpdate(d.offset(x, -1, z), MISSING_CHECKER_BLOCK.get().defaultBlockState());
                    sp.teleportTo(target, 0.5, 100.0, 0.5, sp.getYRot(), sp.getXRot());
                    target.playSound(null, d, SoundEvents.LIGHTNING_BOLT_THUNDER, SoundSource.BLOCKS, 0.6f, 1.8f);
                }
            }
            return InteractionResult.sidedSuccess(l.isClientSide);
        }
    });

    private static <T extends Block> RegistryObject<T> reg(String name, Supplier<T> b) {
        RegistryObject<T> r = BLOCKS.register(name, b);
        ModItems.ITEMS.register(name, () -> new BlockItem(r.get(), new Item.Properties()));
        return r;
    }
}
""")

print("ETAPE 2 TERMINEE : Les 11 blocs sont crees !")
