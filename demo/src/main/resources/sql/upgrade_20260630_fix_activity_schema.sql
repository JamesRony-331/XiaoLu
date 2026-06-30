create database if not exists social
    default character set utf8mb4
    collate utf8mb4_general_ci;

use social;

drop procedure if exists add_column_if_not_exists;

delimiter //
create procedure add_column_if_not_exists(
    in p_table_name varchar(64),
    in p_column_name varchar(64),
    in p_alter_sql text
)
begin
    if not exists (
        select 1
        from information_schema.columns
        where table_schema = database()
          and table_name = p_table_name
          and column_name = p_column_name
    ) then
        set @sql = p_alter_sql;
        prepare stmt from @sql;
        execute stmt;
        deallocate prepare stmt;
    end if;
end//
delimiter ;

-- 旧库已经建过 app_activity 时，create table if not exists 不会自动补字段。
call add_column_if_not_exists(
    'app_activity',
    'signup_start_time',
    'alter table app_activity add column signup_start_time datetime null comment ''报名开始时间'' after end_time'
);

call add_column_if_not_exists(
    'app_activity',
    'signup_end_time',
    'alter table app_activity add column signup_end_time datetime null comment ''报名结束时间'' after signup_start_time'
);

update app_activity
set signup_start_time = ifnull(signup_start_time, '2026-06-01 00:00:00'),
    signup_end_time = ifnull(signup_end_time, date_sub(start_time, interval 1 day))
where signup_start_time is null
   or signup_end_time is null;

alter table app_activity
    modify column signup_start_time datetime not null comment '报名开始时间',
    modify column signup_end_time datetime not null comment '报名结束时间';

-- 报名表如果是旧版本，也补上备注字段，和 ActivityRegistrationPO.remark 对齐。
call add_column_if_not_exists(
    'activity_registration',
    'remark',
    'alter table activity_registration add column remark varchar(200) null comment ''报名备注'' after amount'
);

drop procedure if exists add_column_if_not_exists;
