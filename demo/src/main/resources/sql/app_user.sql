create database if not exists social
    default character set utf8mb4
    collate utf8mb4_general_ci;

use social;

create table if not exists app_user (
    id int unsigned not null auto_increment comment '用户ID',
    name varchar(30) not null comment '姓名',
    phone varchar(11) not null comment '手机号',
    password varchar(64) not null comment '加盐MD5密码',
    salt varchar(16) not null comment '密码盐',
    community varchar(50) not null comment '社区',
    room varchar(50) not null comment '房号',
    status tinyint not null default 1 comment '状态：1正常 0停用',
    create_time datetime not null default current_timestamp comment '创建时间',
    update_time datetime not null default current_timestamp on update current_timestamp comment '更新时间',
    primary key (id),
    unique key uk_app_user_phone (phone)
) engine=InnoDB default charset=utf8mb4 comment='用户表';
