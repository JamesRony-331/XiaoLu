package com.working.demo.entity.vo.home;

import lombok.Data;

import java.time.LocalDateTime;

@Data
public class NoticeVO {

    private Integer id;

    private String noticeId;

    private String title;

    private String content;

    private LocalDateTime publishTime;

    private String publishTimeText;
}
