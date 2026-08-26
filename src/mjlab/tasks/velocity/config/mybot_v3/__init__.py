from mjlab.tasks.registry import register_mjlab_task
from mjlab.tasks.velocity.rl import VelocityOnPolicyRunner

from .env_cfgs import (
  mybot_v3_flat_env_cfg,
  mybot_v3_rough_env_cfg,
)
from .rl_cfg import mybot_v3_ppo_runner_cfg

register_mjlab_task(
  task_id="Mjlab-Velocity-Rough-MyBot-V3",
  env_cfg=mybot_v3_rough_env_cfg(),
  play_env_cfg=mybot_v3_rough_env_cfg(play=True),
  rl_cfg=mybot_v3_ppo_runner_cfg(),
  runner_cls=VelocityOnPolicyRunner,
)

register_mjlab_task(
  task_id="Mjlab-Velocity-Flat-MyBot-V3",
  env_cfg=mybot_v3_flat_env_cfg(),
  play_env_cfg=mybot_v3_flat_env_cfg(play=True),
  rl_cfg=mybot_v3_ppo_runner_cfg(),
  runner_cls=VelocityOnPolicyRunner,
)
