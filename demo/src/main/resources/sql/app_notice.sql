create database if not exists social
    default character set utf8mb4
    collate utf8mb4_general_ci;

use social;

create table if not exists app_notice (
    id int unsigned not null auto_increment comment '公告ID',
    notice_id varchar(64) not null comment '公告业务ID',
    title varchar(100) not null comment '公告标题',
    content text not null comment '公告正文',
    publish_time datetime not null comment '发布时间',
    status tinyint not null default 1 comment '状态：1发布 0下架',
    sort int not null default 0 comment '排序值',
    create_time datetime not null default current_timestamp comment '创建时间',
    update_time datetime not null default current_timestamp on update current_timestamp comment '更新时间',
    primary key (id),
    unique key uk_app_notice_notice_id (notice_id)
) engine=InnoDB default charset=utf8mb4 comment='社区公告表';

insert into app_notice (notice_id, title, content, publish_time, status, sort) values
('notice-20260701', '社区活动报名开放通知', '本月社区活动报名已开放，居民可在活动中心查看详情并完成报名。', '2026-07-01 09:00:00', 1, 100),
('notice-20260702', '暑期亲子服务安排', '社区暑期亲子服务将陆续开展，请居民关注首页推荐活动和社区公告。', '2026-07-02 09:00:00', 1, 90),
('notice-20260703', '无废社区共建倡议', '欢迎居民参与垃圾分类、旧物循环和低碳生活主题活动，共建绿色社区。', '2026-07-03 09:00:00', 1, 80)
on duplicate key update
    title = values(title),
    content = values(content),
    publish_time = values(publish_time),
    status = values(status),
    sort = values(sort);
