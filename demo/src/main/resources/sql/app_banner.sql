create database if not exists social
    default character set utf8mb4
    collate utf8mb4_general_ci;

use social;

create table if not exists app_banner (
    id int unsigned not null auto_increment comment '轮播图ID',
    title varchar(100) not null comment '标题',
    image_url varchar(255) not null comment '图片地址',
    link_type varchar(20) not null default 'activity' comment '跳转类型：activity活动 notice公告 none不跳转',
    link_id varchar(64) null comment '跳转业务ID',
    status tinyint not null default 1 comment '状态：1启用 0停用',
    sort int not null default 0 comment '排序值',
    create_time datetime not null default current_timestamp comment '创建时间',
    update_time datetime not null default current_timestamp on update current_timestamp comment '更新时间',
    primary key (id)
) engine=InnoDB default charset=utf8mb4 comment='首页轮播图表';

insert into app_banner (title, image_url, link_type, link_id, status, sort) values
('亲子手作课堂', '/assets/home/activity-1.png', 'activity', 'family-20260721', 1, 100),
('社区健康义诊', '/assets/home/activity-3.png', 'activity', 'health-20260728', 1, 90),
('无废社区共建日', '/assets/home/activity-4.png', 'activity', 'recycle-20260803', 1, 80)
on duplicate key update title = values(title);
